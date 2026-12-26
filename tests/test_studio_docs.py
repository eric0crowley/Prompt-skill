import unittest
from tools.validate import ROOT, validate_markdown_links, validate_skill


class StudioDocumentationTests(unittest.TestCase):
    def test_skill_and_all_inline_local_links(self):
        directory = ROOT / 'skills/agent-workflows/multi-agent-studio'
        self.assertEqual(validate_skill(directory / 'SKILL.md', ROOT), [])
        for path in directory.rglob('*.md'):
            with self.subTest(path=path):
                self.assertEqual(validate_markdown_links(path, ROOT), [])
