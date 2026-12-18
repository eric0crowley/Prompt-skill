import tempfile
import unittest
from pathlib import Path
from tools.validate import validate_skill, validate_references

class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.skill = self.root / 'sample-skill' / 'SKILL.md'
        self.skill.parent.mkdir()
        self.addCleanup(self.tmp.cleanup)

    def test_valid_skill(self):
        self.skill.write_text('---\nname: sample-skill\ndescription: Do a useful task.\n---\nBody\n')
        self.assertEqual(validate_skill(self.skill, self.root), [])

    def test_invalid_and_mismatched_name(self):
        self.skill.write_text('---\nname: Bad--name\ndescription: test\n---\n')
        self.assertEqual(len(validate_skill(self.skill, self.root)), 2)

    def test_missing_frontmatter(self):
        self.skill.write_text('no frontmatter')
        self.assertIn('missing frontmatter', validate_skill(self.skill, self.root)[0])

    def test_broken_reference_and_repair(self):
        doc = self.root / 'README.md'
        doc.write_text('`arena-agent-mode/SKILL.md`\n')
        self.assertEqual(len(validate_references(doc, self.root)), 1)
        (self.root / 'arena-agent-mode').mkdir()
        (self.root / 'arena-agent-mode' / 'SKILL.md').touch()
        self.assertEqual(validate_references(doc, self.root), [])

if __name__ == '__main__':
    unittest.main()
