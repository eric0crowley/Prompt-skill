"""Check consistency of claimed engineering/QA/release evidence; not an authority."""
import argparse
import json
import re
import sys

STATES = ('planned', 'in_progress', 'blocked', 'implemented', 'engineering_verified',
          'awaiting_independent_qa', 'qa_passed', 'qa_partial', 'qa_failed',
          'owner_accepted', 'released')
FIELDS = {'state','result_sha','engineer','engineering','qa','owner_approval','release_approval','release_evidence'}


def _text(x):
    return isinstance(x, str) and bool(x.strip())


def _sha(x):
    return isinstance(x, str) and bool(re.fullmatch(r'(?:[0-9a-f]{40}|[0-9a-f]{64})', x))


def _evidence(x):
    return isinstance(x, list) and all(_text(item) for item in x)


def check(record):
    if not isinstance(record, dict) or set(record) != FIELDS:
        return ['record must contain exactly the documented fields']
    issues = []
    state = record['state']
    if not isinstance(state, str) or state not in STATES:
        issues.append('invalid state')
        return issues
    sha = record['result_sha']
    if (sha is not None and not _sha(sha)) or (state not in ('planned','in_progress','blocked') and not _sha(sha)):
        issues.append('result_sha must be a full Git object ID for implemented work')
    if not _text(record['engineer']):
        issues.append('engineer must be nonempty')
    if type(record['owner_approval']) is not bool or type(record['release_approval']) is not bool or not _evidence(record['release_evidence']):
        issues.append('invalid approval or release evidence fields')
    eng, qa = record['engineering'], record['qa']
    eng_ok = (isinstance(eng, dict) and set(eng) == {'status','sha','evidence'} and
              eng['status'] == 'passed' and _sha(sha) and eng['sha'] == sha and
              _evidence(eng['evidence']) and bool(eng['evidence']))
    if eng is not None and (not isinstance(eng, dict) or set(eng) != {'status','sha','evidence'} or
                            not isinstance(eng.get('status'), str) or eng.get('status') not in ('passed','failed','not_run','unavailable') or
                            not _sha(eng.get('sha')) or not _evidence(eng.get('evidence'))):
        issues.append('invalid engineering record')
    if state in ('engineering_verified','awaiting_independent_qa','qa_passed','owner_accepted','released') and not eng_ok:
        issues.append('passed engineering check and evidence for result SHA required')
    qa_valid = (isinstance(qa, dict) and set(qa) == {'verdict','sha','reviewer','evidence'} and
                isinstance(qa['verdict'], str) and qa['verdict'] in ('passed','partial','failed') and
                _sha(qa['sha']) and _text(qa['reviewer']) and _evidence(qa['evidence']))
    if qa is not None and not qa_valid:
        issues.append('invalid QA record')
    if state in ('qa_passed','qa_partial','qa_failed','owner_accepted','released'):
        expected = {'qa_passed':'passed', 'qa_partial':'partial', 'qa_failed':'failed',
                    'owner_accepted':'passed', 'released':'passed'}[state]
        if not qa_valid or qa['verdict'] != expected or qa['sha'] != sha or qa['reviewer'] == record['engineer']:
            issues.append('matching verdict, result SHA and distinct reviewer label required')
        elif expected == 'passed' and not qa['evidence']:
            issues.append('passed QA requires evidence')
    if state in ('owner_accepted','released') and record['owner_approval'] is not True:
        issues.append('owner approval required')
    if state == 'released' and (record['release_approval'] is not True or not record['release_evidence']):
        issues.append('release approval and evidence required')
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__); parser.add_argument('file'); args = parser.parse_args()
    def unique(pairs):
        d = {}
        for k, v in pairs:
            if k in d: raise ValueError('duplicate JSON key')
            d[k] = v
        return d
    try:
        with open(args.file, encoding='utf-8') as f:
            obj = json.load(f, object_pairs_hook=unique)
        issues = check(obj)
    except (OSError, ValueError) as exc:
        print(f'cannot read record: {type(exc).__name__}', file=sys.stderr); return 2
    for issue in issues:
        print('FAIL:', issue)
    print(f'{len(issues)} issue(s); claims only; no identity, approval, artifact or evidence verified')
    return 1 if issues else 0


if __name__ == '__main__':
    raise SystemExit(main())
