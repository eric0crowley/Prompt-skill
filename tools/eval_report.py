"""Describe preplanned paired binary observations; does not run agents."""
import argparse
import json
import sys


def load_json(text):
    def unique(pairs):
        out = {}
        for k, v in pairs:
            if k in out:
                raise ValueError('duplicate JSON key')
            out[k] = v
        return out
    def invalid_constant(_):
        raise ValueError('non-finite JSON number')
    return json.loads(text, object_pairs_hook=unique, parse_constant=invalid_constant)


def _key(row):
    if not isinstance(row, dict):
        raise ValueError('entry must be an object')
    task, trial = row.get('task'), row.get('trial')
    if not isinstance(task, str) or not task.strip() or type(trial) is not int or trial < 1:
        raise ValueError('invalid task or trial')
    return task, trial


def report(data):
    if not isinstance(data, dict) or set(data) != {'planned', 'results'} or not all(isinstance(data[x], list) for x in ('planned', 'results')):
        raise ValueError('expected planned and results lists')
    planned = set()
    for row in data['planned']:
        k = _key(row)
        if set(row) != {'task', 'trial'} or k in planned:
            raise ValueError('invalid or duplicate plan')
        planned.add(k)
    if not planned:
        raise ValueError('empty plan')
    observations = {}
    for row in data['results']:
        k, arm, status = _key(row), row.get('arm'), row.get('status')
        if k not in planned or arm not in ('baseline', 'candidate') or status not in ('scored', 'invalid', 'incomplete'):
            raise ValueError('unknown task, arm or status')
        fields = {'task', 'trial', 'arm', 'status'}
        if status == 'scored':
            fields.add('success')
            if type(row.get('success')) is not bool:
                raise ValueError('success must be boolean')
        if set(row) != fields or (k, arm) in observations:
            raise ValueError('invalid fields or duplicate observation')
        observations[k, arm] = row
    cats = ('scored', 'missing', 'invalid', 'incomplete')
    arms = ('baseline', 'candidate')
    out = {'pairs': {'planned':len(planned), **dict.fromkeys(cats, 0)},
           'arms': {a:dict.fromkeys(cats, 0) for a in arms},
           'outcomes': dict.fromkeys(('both_fail','candidate_only','baseline_only','both_succeed'), 0)}
    for k in planned:
        rows = [observations.get((k, a)) for a in arms]
        for arm, row in zip(arms, rows):
            out['arms'][arm]['missing' if row is None else row['status']] += 1
        if any(r is None for r in rows): status = 'missing'
        elif any(r['status'] == 'invalid' for r in rows): status = 'invalid'
        elif any(r['status'] == 'incomplete' for r in rows): status = 'incomplete'
        else: status = 'scored'
        out['pairs'][status] += 1
        if status == 'scored':
            categories = {(False,False):'both_fail', (False,True):'candidate_only', (True,False):'baseline_only', (True,True):'both_succeed'}
            out['outcomes'][categories[rows[0]['success'],rows[1]['success']]] += 1
    n = out['pairs']['scored']
    out['paired_difference'] = (out['outcomes']['candidate_only'] - out['outcomes']['baseline_only']) / n if n else None
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file')
    args = parser.parse_args()
    try:
        with open(args.file, encoding='utf-8') as f:
            result = report(load_json(f.read()))
        print(json.dumps(result, indent=2, sort_keys=True))
        return 0
    except (ValueError, OSError) as exc:
        print(f'invalid input: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
