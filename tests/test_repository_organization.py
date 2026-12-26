"""Guard the categorized tracked layout without touching local untracked data."""
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class RepositoryOrganizationTests(unittest.TestCase):
    def test_tracked_root_contains_only_published_categories(self):
        raw = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT)
        tracked = [p for p in raw.decode('utf-8').split('\0') if p]
        roots = {path.split('/', 1)[0] for path in tracked}
        allowed = {'.gitattributes', '.github', '.gitignore', 'README.md',
                   'archives', 'catalog', 'collections', 'docs',
                   'requirements.txt', 'skills', 'tests', 'tools'}
        self.assertEqual(roots, allowed)
        self.assertFalse(any('project-records' in p.split('/') for p in tracked))

    def test_legacy_write_workflows_do_not_run_on_push(self):
        for path in sorted((ROOT / '.github/workflows').glob('drive-*.yml')):
            text = path.read_text(encoding='utf-8')
            if 'contents: write' not in text:
                continue
            with self.subTest(workflow=path.name):
                event_block = text.split('\npermissions:', 1)[0]
                self.assertIn('workflow_dispatch:', event_block)
                self.assertNotIn('\n  push:', event_block)


if __name__ == '__main__':
    unittest.main()
