"""Read-only local Git preflight; a remote-tracking ref may be stale."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys


class PreflightError(Exception):
    pass


def _git(root, *args, allowed=(0,)):
    try:
        p = subprocess.run(['git', '-C', str(root), *args], capture_output=True,
                           text=True, timeout=20, check=False)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise PreflightError('git unavailable or timed out') from exc
    if p.returncode not in allowed:
        raise PreflightError('git command failed; verify repository and base ref')
    return p.returncode, p.stdout.strip()


def inspect(root, reference, *, expected_branch=None, expected_head=None, expected_base=None):
    root = Path(root).resolve()
    if expected_branch is not None and (not isinstance(expected_branch, str) or not expected_branch.strip() or any(c in expected_branch for c in '\r\n\x00')):
        raise PreflightError('expected branch must be nonempty text')
    for label, value in (('expected head', expected_head), ('expected base', expected_base)):
        if value is not None and (not isinstance(value, str) or not re.fullmatch(r'(?:[0-9a-f]{40}|[0-9a-f]{64})', value)):
            raise PreflightError(f'{label} must be a full lowercase Git object ID')
    # Only remote-tracking refs; no option injection or arbitrary revisions.
    if not isinstance(reference, str) or not re.fullmatch(r'refs/remotes/[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9._/-]+', reference):
        raise PreflightError('base must be a remote-tracking ref')
    code, _ = _git(root, 'check-ref-format', reference, allowed=(0, 1))
    if code:
        raise PreflightError('invalid base ref')
    _, head = _git(root, 'rev-parse', '--verify', 'HEAD^{commit}')
    _, base = _git(root, 'rev-parse', '--verify', reference + '^{commit}')
    rc, branch = _git(root, 'symbolic-ref', '--quiet', '--short', 'HEAD', allowed=(0, 1))
    branch = branch if rc == 0 else None
    _, changes = _git(root, 'status', '--porcelain=v1', '--untracked-files=normal')
    _, shallow_value = _git(root, 'rev-parse', '--is-shallow-repository')
    if shallow_value not in ('true', 'false'):
        raise PreflightError('cannot determine history depth')
    shallow = shallow_value == 'true'
    if head == base:
        relation = 'equal'
    elif shallow:
        relation = 'unknown_shallow'
    else:
        base_ancestor, _ = _git(root, 'merge-base', '--is-ancestor', base, head, allowed=(0, 1))
        head_ancestor, _ = _git(root, 'merge-base', '--is-ancestor', head, base, allowed=(0, 1))
        relation = 'ahead' if base_ancestor == 0 else 'behind' if head_ancestor == 0 else 'diverged'
    # A paused merge/rebase/cherry-pick is not a safe fresh baseline.
    pending = []
    for name in ('MERGE_HEAD', 'CHERRY_PICK_HEAD', 'REVERT_HEAD', 'rebase-merge', 'rebase-apply', 'BISECT_LOG'):
        _, p = _git(root, 'rev-parse', '--git-path', name)
        path = Path(p)
        if not path.is_absolute():
            path = root / path
        if path.exists():
            pending.append(name)
    task_checks = {'branch_matches': None if expected_branch is None else branch == expected_branch,
                   'head_matches': None if expected_head is None else head == expected_head,
                   'base_matches': None if expected_base is None else base == expected_base}
    return {'head': head, 'base_ref': reference, 'base': base, 'branch': branch,
            'dirty': bool(changes), 'shallow': shallow, 'pending_operations': pending, 'relation': relation,
            'task_checks': task_checks,
            'locally_ready': bool(branch and not changes and not pending and relation == 'equal' and
                                  all(v is not False for v in task_checks.values())),
            'remote_freshness': 'unknown: local tracking ref only; fetch separately if authorized'}


def inspect_remote(root, remote, branch):
    """Compare an explicitly selected configured remote's current tip to its cache."""
    root = Path(root).resolve()
    if not isinstance(remote, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', remote):
        raise PreflightError('invalid remote name')
    if not isinstance(branch, str) or not branch or branch.startswith('-'):
        raise PreflightError('invalid branch name')
    ref = 'refs/heads/' + branch
    cache_ref = f'refs/remotes/{remote}/{branch}'
    for candidate in (ref, cache_ref):
        code, _ = _git(root, 'check-ref-format', candidate, allowed=(0, 1))
        if code:
            raise PreflightError('invalid remote branch ref')
    _, cached = _git(root, 'rev-parse', '--verify', cache_ref + '^{commit}')
    _, output = _git(root, 'ls-remote', '--exit-code', '--refs', remote, ref)
    lines = output.splitlines()
    if len(lines) != 1:
        raise PreflightError('remote did not return exactly one branch')
    fields = lines[0].split('\t')
    if len(fields) != 2 or fields[1] != ref or not re.fullmatch(r'(?:[0-9a-f]{40}|[0-9a-f]{64})', fields[0]):
        raise PreflightError('unexpected remote response')
    return {'remote': remote, 'branch': branch, 'remote_sha': fields[0],
            'cached_sha': cached, 'matches_cached': fields[0] == cached,
            'note': 'Remote may change immediately after this read; this is not a lock.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', default='.')
    parser.add_argument('--base', required=True, help='local remote-tracking ref, e.g. refs/remotes/origin/main')
    parser.add_argument('--verify-remote', action='store_true', help='opt in to read the corresponding configured remote')
    parser.add_argument('--expected-branch', help='declared task branch')
    parser.add_argument('--expected-head', help='declared full task HEAD object ID')
    parser.add_argument('--expected-base', help='declared full base object ID')
    args = parser.parse_args()
    try:
        result = inspect(args.repo, args.base, expected_branch=args.expected_branch,
                         expected_head=args.expected_head, expected_base=args.expected_base)
        if args.verify_remote:
            remote, branch = args.base.removeprefix('refs/remotes/').split('/', 1)
            result['remote_observation'] = inspect_remote(args.repo, remote, branch)
            result['remote_freshness'] = 'observed via ls-remote; may change immediately'
    except PreflightError as exc:
        print(f'preflight unavailable: {exc}', file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    ready = result['locally_ready'] and (not args.verify_remote or result['remote_observation']['matches_cached'])
    return 0 if ready else 1


if __name__ == '__main__':
    raise SystemExit(main())
