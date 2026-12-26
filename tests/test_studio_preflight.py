import subprocess
import tempfile
import unittest
from pathlib import Path
from tools.studio_preflight import inspect, inspect_remote, PreflightError


def git(root, *args):
    return subprocess.run(['git', '-C', str(root), *args], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True).stdout.strip()


class PreflightTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        git(self.root, 'init', '-q')
        git(self.root, 'config', 'user.email', 'test@example.invalid')
        git(self.root, 'config', 'user.name', 'Test')
        (self.root / 'f').write_text('one')
        git(self.root, 'add', 'f'); git(self.root, 'commit', '-qm', 'one')
        self.base = git(self.root, 'rev-parse', 'HEAD')
        git(self.root, 'update-ref', 'refs/remotes/origin/main', self.base)

    def test_equal_clean_and_untracked(self):
        result = inspect(self.root, 'refs/remotes/origin/main')
        self.assertEqual(result['relation'], 'equal')
        self.assertTrue(result['locally_ready'])
        (self.root / 'untracked').write_text('private contents')
        result = inspect(self.root, 'refs/remotes/origin/main')
        self.assertTrue(result['dirty']); self.assertFalse(result['locally_ready'])
        self.assertNotIn('private contents', str(result))

    def test_declared_task_branch_and_revision_gate(self):
        branch = git(self.root, 'symbolic-ref', '--short', 'HEAD')
        ok = inspect(self.root, 'refs/remotes/origin/main', expected_branch=branch,
                     expected_head=self.base, expected_base=self.base)
        self.assertTrue(ok['locally_ready'])
        self.assertTrue(ok['task_checks']['branch_matches'])
        wrong_branch = inspect(self.root, 'refs/remotes/origin/main', expected_branch='other')
        self.assertFalse(wrong_branch['locally_ready'])
        self.assertFalse(wrong_branch['task_checks']['branch_matches'])
        wrong_sha = 'b' * len(self.base)
        stale = inspect(self.root, 'refs/remotes/origin/main', expected_head=wrong_sha, expected_base=wrong_sha)
        self.assertFalse(stale['locally_ready'])
        self.assertFalse(stale['task_checks']['head_matches'])
        self.assertFalse(stale['task_checks']['base_matches'])
        with self.assertRaises(PreflightError):
            inspect(self.root, 'refs/remotes/origin/main', expected_head='main')

    def test_ahead_behind_and_diverged(self):
        (self.root / 'f').write_text('two')
        git(self.root, 'commit', '-qam', 'two')
        self.assertEqual(inspect(self.root, 'refs/remotes/origin/main')['relation'], 'ahead')
        second = git(self.root, 'rev-parse', 'HEAD')
        git(self.root, 'update-ref', 'refs/remotes/origin/main', second)
        git(self.root, 'reset', '--hard', self.base)
        self.assertEqual(inspect(self.root, 'refs/remotes/origin/main')['relation'], 'behind')
        (self.root / 'f').write_text('three'); git(self.root, 'commit', '-qam', 'three')
        self.assertEqual(inspect(self.root, 'refs/remotes/origin/main')['relation'], 'diverged')
        self.assertFalse(inspect(self.root, 'refs/remotes/origin/main')['locally_ready'])

    def test_remote_check_identifies_outdated_local_ref(self):
        bare = self.root / 'remote.git'
        git(self.root, 'init', '--bare', '-q', str(bare))
        git(self.root, 'remote', 'add', 'origin', str(bare))
        git(self.root, 'push', '-q', 'origin', 'HEAD:refs/heads/main')
        result = inspect_remote(self.root, 'origin', 'main')
        self.assertTrue(result['matches_cached'])
        (self.root / 'f').write_text('new')
        git(self.root, 'commit', '-qam', 'new')
        git(self.root, 'push', '-q', 'origin', 'HEAD:refs/heads/main')
        # git push updates the tracking ref: simulate an out-of-date local view.
        git(self.root, 'update-ref', 'refs/remotes/origin/main', self.base)
        result = inspect_remote(self.root, 'origin', 'main')
        self.assertFalse(result['matches_cached'])
        self.assertNotEqual(result['remote_sha'], result['cached_sha'])
        with self.assertRaises(PreflightError): inspect_remote(self.root, '--upload-pack=x', 'main')
        with self.assertRaises(PreflightError): inspect_remote(self.root, 'origin', '../main')
        with self.assertRaises(PreflightError): inspect_remote(self.root, 'origin', 'absent')

    def test_shallow_history_never_claims_ancestry(self):
        (self.root / 'f').write_text('two'); git(self.root, 'commit', '-qam', 'two')
        head = git(self.root, 'rev-parse', 'HEAD')
        (self.root / '.git' / 'shallow').write_text(head + '\n')
        result = inspect(self.root, 'refs/remotes/origin/main')
        self.assertTrue(result['shallow'])
        self.assertEqual(result['relation'], 'unknown_shallow')
        self.assertFalse(result['locally_ready'])

    def test_in_progress_merge_is_not_ready(self):
        (self.root / '.git' / 'MERGE_HEAD').write_text(self.base + '\n')
        result = inspect(self.root, 'refs/remotes/origin/main')
        self.assertIn('MERGE_HEAD', result['pending_operations'])
        self.assertFalse(result['locally_ready'])

    def test_missing_base_detached_and_invalid_reference(self):
        with self.assertRaises(PreflightError): inspect(self.root, 'refs/remotes/origin/missing')
        with self.assertRaises(PreflightError): inspect(self.root, '--help')
        with self.assertRaises(PreflightError): inspect(self.root, 'refs/remotes/origin')
        git(self.root, 'checkout', '-q', '--detach')
        result = inspect(self.root, 'refs/remotes/origin/main')
        self.assertIsNone(result['branch']); self.assertFalse(result['locally_ready'])
