"""Validate the shape of an offline handoff; it verifies no external facts."""
import argparse
import json
from pathlib import PurePosixPath
import re
import sys

FIELDS = {'task_id', 'sender', 'receiver', 'base_sha', 'result_sha', 'changed_files',
          'contracts', 'tests', 'remaining', 'blockers', 'requested_action', 'delivery_status'}
OPTIONAL = {'record_reference', 'ack_reference', 'action_reference'}
STATES = ('prepared', 'published', 'acknowledged', 'acted_on')


def text(value):
    return isinstance(value, str) and bool(value.strip())


def validate(obj):
    if not isinstance(obj, dict):
        return ['handoff must be an object']
    issues = []
    if FIELDS - obj.keys() or obj.keys() - FIELDS - OPTIONAL:
        issues.append('missing or unknown fields')
    for name in ('task_id', 'sender', 'receiver', 'remaining', 'blockers', 'requested_action'):
        if not text(obj.get(name)):
            issues.append(f'{name} must be nonempty text')
    for name in ('base_sha', 'result_sha'):
        value = obj.get(name)
        if not isinstance(value, str) or not re.fullmatch(r'(?:[0-9a-f]{40}|[0-9a-f]{64})', value):
            issues.append(f'{name} must be a full lowercase Git object ID')
    paths = obj.get('changed_files')
    if not isinstance(paths, list) or any(not text(p) or '\\' in p or '\x00' in p or PurePosixPath(p).is_absolute() or '..' in PurePosixPath(p).parts or not PurePosixPath(p).parts for p in paths):
        issues.append('changed_files must contain repository-relative paths')
    contracts = obj.get('contracts')
    if not isinstance(contracts, list) or any(not text(v) for v in contracts):
        issues.append('contracts must be a list of nonempty strings')
    tests = obj.get('tests')
    if not isinstance(tests, list) or any(not isinstance(t, dict) or set(t) != {'command', 'outcome'} or not text(t.get('command')) or t.get('outcome') not in ('passed', 'failed', 'not_run') for t in tests):
        issues.append('tests must list command and passed/failed/not_run outcome')
    state = obj.get('delivery_status')
    if state not in STATES:
        issues.append('invalid delivery_status')
    else:
        needed = {'published': ('record_reference',), 'acknowledged': ('record_reference', 'ack_reference'),
                  'acted_on': ('record_reference', 'ack_reference', 'action_reference')}.get(state, ())
        for name in needed:
            if not text(obj.get(name)):
                issues.append(f'{name} required for {state}')
    for name in OPTIONAL & obj.keys():
        if not text(obj[name]):
            issues.append(f'{name} must be nonempty text')
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file')
    args = parser.parse_args()
    def unique(pairs):
        result = {}
        for k, v in pairs:
            if k in result:
                raise ValueError('duplicate JSON key')
            result[k] = v
        return result
    try:
        with open(args.file, encoding='utf-8') as f:
            obj = json.load(f, object_pairs_hook=unique)
        issues = validate(obj)
    except (ValueError, OSError) as exc:
        print(f'invalid input: {type(exc).__name__}', file=sys.stderr)
        return 2
    for issue in issues:
        print('FAIL:', issue)
    print(f'{len(issues)} issue(s); format only; no delivery or identity verified')
    return 1 if issues else 0


if __name__ == '__main__':
    raise SystemExit(main())
