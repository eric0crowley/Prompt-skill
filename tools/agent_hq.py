"""Local Agent HQ message staging; no Drive access or distributed locking."""
import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import re
import stat
import sys
import tempfile
import uuid


class HQError(Exception):
    pass


FIELDS = {'schema_version','message_id','project_id','task_id','author_id','author_role',
          'timestamp','type','status','related_messages','facts','assumptions','opinions',
          'evidence','verification','task_owner','task_status','code'}
KINDS = {'AGENT_REGISTRATION','TASK_ASSIGNMENT','TASK_ACCEPTED','PROGRESS_UPDATE',
         'ENGINEERING_REPORT','QA_REPORT','REVIEW_REQUEST','REVIEW_RESPONSE',
         'TECHNICAL_DISAGREEMENT','BLOCKER','HANDOVER','DECISION','TASK_COMPLETED',
         'ACKNOWLEDGMENT','QUESTION','RESPONSE'}
TASK_STATES = {'backlog','ready','assigned','in_progress','blocked','review','integration','verified','done'}
VERIFY = {'unverified','verified','failed','not_run'}
MAX_BYTES = 1024 * 1024


def _text(value):
    return isinstance(value, str) and bool(value.strip()) and '\x00' not in value


def _id(value):
    try:
        return isinstance(value, str) and str(uuid.UUID(value)) == value
    except (ValueError, AttributeError, TypeError):
        return False


def _member(value, allowed):
    return isinstance(value, str) and value in allowed


def _list_text(value):
    return isinstance(value, list) and all(_text(x) for x in value)


def validate(obj):
    if not isinstance(obj, dict):
        return ['message must be an object']
    issues = []
    if set(obj) != FIELDS:
        issues.append('missing or unknown fields')
    if type(obj.get('schema_version')) is not int or obj.get('schema_version') != 1:
        issues.append('schema_version must be 1')
    if not _id(obj.get('message_id')):
        issues.append('message_id must be a canonical UUID')
    for key in ('project_id','author_id','author_role'):
        if not _text(obj.get(key)):
            issues.append(f'{key} must be nonempty text')
    timestamp = obj.get('timestamp')
    try:
        if not isinstance(timestamp, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,6})?(?:Z|[+-]\d{2}:\d{2})', timestamp):
            raise ValueError()
        if datetime.fromisoformat(timestamp.replace('Z', '+00:00')).utcoffset() is None:
            raise ValueError()
    except ValueError:
        issues.append('timestamp must be a valid timezone-aware RFC3339 timestamp')
    if not _member(obj.get('type'), KINDS):
        issues.append('invalid type')
    if obj.get('status') != 'final':
        issues.append('only final immutable messages can be staged')
    refs = obj.get('related_messages')
    if not isinstance(refs, list) or any(not _id(x) for x in refs) or len(refs) != len(set(refs)) or obj.get('message_id') in refs:
        issues.append('related_messages must contain distinct other UUIDs')
    elif obj.get('type') in ('ACKNOWLEDGMENT','REVIEW_RESPONSE','RESPONSE','TECHNICAL_DISAGREEMENT') and not refs:
        issues.append('response needs a related message')
    for key in ('facts','assumptions','opinions'):
        if not _list_text(obj.get(key)):
            issues.append(f'{key} must be a list of nonempty strings')
    evidence = obj.get('evidence')
    if not isinstance(evidence, list) or any(not isinstance(e, dict) or set(e) != {'reference','status'} or not _text(e.get('reference')) or not _member(e.get('status'), VERIFY) for e in evidence):
        issues.append('evidence must contain reference and verification status')
    if not _member(obj.get('verification'), VERIFY):
        issues.append('invalid verification')
    task = obj.get('task_id')
    if task is None:
        if obj.get('task_owner') is not None or obj.get('task_status') is not None:
            issues.append('non-task message must not claim task state')
    elif not _text(task) or not _text(obj.get('task_owner')) or not _member(obj.get('task_status'), TASK_STATES):
        issues.append('task messages need task ID, owner and status')
    code = obj.get('code')
    if code is not None and (not isinstance(code, dict) or set(code) != {'repository','branch','commit'} or not _text(code.get('repository')) or not _text(code.get('branch')) or not isinstance(code.get('commit'), str) or not re.fullmatch(r'(?:[0-9a-f]{40}|[0-9a-f]{64})', code['commit'])):
        issues.append('code must contain repository, branch and full Git commit ID')
    return issues


def _unique(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError('duplicate JSON key')
        out[k] = v
    return out


def _load(data):
    if len(data) > MAX_BYTES:
        raise HQError('message exceeds size limit')
    try:
        return json.loads(data, object_pairs_hook=_unique, parse_constant=lambda _: (_ for _ in ()).throw(ValueError('invalid constant')))
    except (ValueError, UnicodeDecodeError) as exc:
        raise HQError('invalid JSON') from exc


def _events(root):
    root = Path(root)
    path = root / 'messages'
    if root.is_symlink() or path.is_symlink() or not root.is_dir() or not path.is_dir():
        raise HQError('workspace or messages directory unavailable or unsafe')
    return path


def init_workspace(root):
    root = Path(root)
    root.mkdir()  # Never open or overwrite an existing workspace.
    (root / 'messages').mkdir()
    (root / 'README.txt').write_text('Local staging only. No Drive upload or distributed task locking.\n', encoding='utf-8')


def read_local(root, message_id):
    if not _id(message_id):
        raise HQError('invalid message ID')
    path = _events(root) / (message_id + '.json')
    try:
        fd = os.open(path, os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_NONBLOCK', 0))
        with os.fdopen(fd, 'rb') as f:
            if not stat.S_ISREG(os.fstat(f.fileno()).st_mode):
                raise HQError('message is not a regular file')
            obj = _load(f.read(MAX_BYTES + 1))
    except OSError as exc:
        raise HQError('message unavailable') from exc
    if validate(obj) or obj['message_id'] != message_id:
        raise HQError('stored message invalid')
    return obj


def publish_local(root, obj):
    issues = validate(obj)
    if issues:
        raise HQError('invalid message: ' + '; '.join(issues))
    directory = _events(root)
    parents = []
    for ref in obj['related_messages']:
        parent = read_local(root, ref)
        parents.append(parent)
        if parent['project_id'] != obj['project_id'] or parent['task_id'] != obj['task_id']:
            raise HQError('related message project or task mismatch')
        if obj['type'] == 'REVIEW_RESPONSE':
            if parent['author_id'] == obj['author_id']:
                raise HQError('review author label must differ from original author label')
            if parent['code'] is not None and (obj['code'] is None or
               any(obj['code'][k] != parent['code'][k] for k in ('repository', 'commit'))):
                raise HQError('review must refer to the same repository and commit')
    if obj['type'] == 'TASK_COMPLETED':
        def verified_evidence(record):
            return record['verification'] == 'verified' and any(e['status'] == 'verified' for e in record['evidence'])
        def matching_review(parent):
            if parent['type'] != 'REVIEW_RESPONSE' or parent['author_id'] == obj['author_id'] or not verified_evidence(parent):
                return False
            if obj['code'] is None:
                return parent['code'] is None
            return parent['code'] is not None and all(parent['code'][k] == obj['code'][k] for k in ('repository', 'commit'))
        if obj['task_status'] != 'done' or not verified_evidence(obj) or not any(matching_review(p) for p in parents):
            raise HQError('completion requires verified evidence and a distinct matching review record')
    data = (json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode('utf-8')
    if len(data) > MAX_BYTES:
        raise HQError('message exceeds size limit')
    temp_name = None
    try:
        with tempfile.NamedTemporaryFile(dir=directory, prefix='.pending-', delete=False) as f:
            temp_name = f.name
            f.write(data); f.flush(); os.fsync(f.fileno())
        # Same-directory hard-link creates a complete file only if the name is free.
        os.link(temp_name, directory / (obj['message_id'] + '.json'))
    except OSError as exc:
        raise HQError('local stage failed or message ID already exists') from exc
    finally:
        if temp_name:
            try:
                os.unlink(temp_name)
            except FileNotFoundError:
                pass
    return obj['message_id']


def overview_local(root):
    """Summarize observations only; never infer an authoritative current owner."""
    directory = _events(root)
    try:
        entries = list(directory.iterdir())
    except OSError as exc:
        raise HQError('cannot list messages') from exc
    files = [p for p in entries if p.name.endswith('.json')]
    if len(files) > 5000:
        raise HQError('too many messages for local overview')
    records = [read_local(root, path.name[:-5]) for path in files]
    known = {m['message_id'] for m in records}
    missing = sorted({ref for m in records for ref in m['related_messages'] if ref not in known})
    tasks = {}
    for m in records:
        if m['task_id'] is None:
            continue
        key = (m['project_id'], m['task_id'])
        bucket = tasks.setdefault(key, {'owners': set(), 'statuses': set(), 'messages': 0})
        bucket['owners'].add(m['task_owner'])
        bucket['statuses'].add(m['task_status'])
        bucket['messages'] += 1
    result = []
    for (project, task), bucket in sorted(tasks.items()):
        owners = sorted(bucket['owners'])
        result.append({'project_id': project, 'task_id': task, 'observed_owners': owners,
                       'observed_statuses': sorted(bucket['statuses']), 'messages': bucket['messages'],
                       'needs_coordinator_review': len(owners) > 1})
    return {'messages': len(records), 'pending_files': sum(p.name.startswith('.pending-') for p in entries),
            'missing_references': missing, 'tasks': result,
            'note': 'Non-atomic local observations only; not current ownership or Drive state.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    for command in ('init','stage','read','overview'):
        p = sub.add_parser(command); p.add_argument('workspace')
        if command == 'stage': p.add_argument('json_file')
        if command == 'read': p.add_argument('message_id')
    args = parser.parse_args()
    try:
        if args.command == 'init':
            init_workspace(args.workspace); print('Local workspace initialized; not synchronized to Drive.')
        elif args.command == 'stage':
            with open(args.json_file, 'rb') as f:
                obj = _load(f.read(MAX_BYTES + 1))
            msg_id = publish_local(args.workspace, obj)
            print(f'Locally staged {msg_id}; not synchronized or acknowledged.')
        elif args.command == 'read':
            print(json.dumps(read_local(args.workspace, args.message_id), ensure_ascii=False, indent=2, sort_keys=True))
        else:
            print(json.dumps(overview_local(args.workspace), ensure_ascii=False, indent=2, sort_keys=True))
    except (HQError, OSError) as exc:
        print(f'Agent HQ error: {exc}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
