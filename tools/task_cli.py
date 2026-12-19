"""CLI for the experimental local task store; not an agent runtime."""
import argparse
import json
import sqlite3
import sys
from pathlib import Path
from . import task_store as tasks

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--db', required=True, help='local SQLite file path')
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('init')
    create = sub.add_parser('create')
    create.add_argument('task_id'); create.add_argument('description')
    create.add_argument('--depends', action='append', default=[])
    claim = sub.add_parser('claim')
    claim.add_argument('task_id'); claim.add_argument('owner')
    submit = sub.add_parser('submit')
    submit.add_argument('task_id'); submit.add_argument('owner')
    submit.add_argument('generation', type=int); submit.add_argument('evidence')
    review = sub.add_parser('review')
    review.add_argument('task_id'); review.add_argument('reviewer')
    reject = sub.add_parser('reject')
    reject.add_argument('task_id'); reject.add_argument('reviewer'); reject.add_argument('reason')
    release = sub.add_parser('release')
    release.add_argument('task_id'); release.add_argument('owner'); release.add_argument('generation', type=int)
    get = sub.add_parser('get'); get.add_argument('task_id')
    history = sub.add_parser('history'); history.add_argument('task_id')
    submissions = sub.add_parser('submissions'); submissions.add_argument('task_id')
    args = parser.parse_args(argv)
    try:
        if args.command != 'init' and not Path(args.db).is_file():
            raise tasks.TaskError('database not found; run init first')
        if args.command == 'init':
            tasks.initialize(args.db); result = {'status': 'initialized'}
        elif args.command == 'create':
            tasks.create(args.db, args.task_id, args.description, args.depends); result = {'status': 'created'}
        elif args.command == 'claim':
            result = {'generation': tasks.claim(args.db, args.task_id, args.owner)}
        elif args.command == 'submit':
            tasks.submit(args.db, args.task_id, args.owner, args.generation, args.evidence); result = {'status': 'submitted'}
        elif args.command == 'review':
            tasks.review(args.db, args.task_id, args.reviewer); result = {'status': 'verified'}
        elif args.command == 'reject':
            tasks.reject(args.db, args.task_id, args.reviewer, args.reason); result = {'status': 'pending'}
        elif args.command == 'submissions':
            tasks.get(args.db, args.task_id)
            result = tasks.submissions(args.db, args.task_id)
        elif args.command == 'release':
            tasks.release(args.db, args.task_id, args.owner, args.generation); result = {'status': 'released'}
        elif args.command == 'history':
            tasks.get(args.db, args.task_id)  # reject unknown tasks rather than return an empty log
            result = tasks.history(args.db, args.task_id)
        else:
            result = tasks.get(args.db, args.task_id)
    except (tasks.TaskError, ValueError, sqlite3.Error, OSError) as exc:
        print(json.dumps({'error': str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False))
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
