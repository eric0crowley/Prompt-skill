import tempfile
import unittest
from pathlib import Path
from tools.validate import validate_skill, validate_references, ROOT, SKILLS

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

    def test_repository_skills_match_directory_names(self):
        for skill in SKILLS:
            with self.subTest(skill=skill):
                errors = validate_skill(ROOT / skill, ROOT)
                self.assertFalse(any("name does not match parent directory" in e for e in errors), errors)

    def test_real_skill_companion_references(self):
        for name in ("build-the-memory.md", "promote-the-prompt.md", "repair-the-drift.md"):
            self.assertEqual(validate_references(ROOT / "skills/prompt-engineering/prompt-engineering-for-vibecoders" / name, ROOT), [])

    def test_missing_relative_companion_is_detected(self):
        self.skill.write_text("`../missing.md`\n")
        self.assertTrue(any("missing ../missing.md" in i for i in validate_references(self.skill, self.root)))

    def test_missing_frontmatter(self):
        self.skill.write_text('no frontmatter')
        self.assertIn('missing frontmatter', validate_skill(self.skill, self.root)[0])

    def test_broken_reference_and_repair(self):
        doc = self.root / 'README.md'
        doc.write_text('`skills/platforms/arena-agent-mode/SKILL.md`\n')
        self.assertEqual(len(validate_references(doc, self.root)), 1)
        (self.root / 'skills/platforms/arena-agent-mode').mkdir(parents=True)
        (self.root / 'skills/platforms/arena-agent-mode' / 'SKILL.md').touch()
        self.assertEqual(validate_references(doc, self.root), [])

if __name__ == '__main__':
    unittest.main()

class MetadataValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.path = self.root / 'sample-skill' / 'SKILL.md'
        self.path.parent.mkdir()

    def check(self, fields):
        self.path.write_text('---\n' + fields + '\n---\nInstructions\n')
        return validate_skill(self.path, self.root)

    def test_folded_description_valid(self):
        self.assertEqual(self.check('name: sample-skill\ndescription: >-\n  Do a task\n  with evidence.'), [])

    def test_malformed_yaml_rejected(self):
        self.assertTrue(any('invalid YAML' in i for i in self.check('name: [broken\ndescription: x')))

    def test_duplicate_keys_rejected(self):
        self.assertTrue(any('invalid YAML' in i for i in self.check('name: sample-skill\nname: other\ndescription: x')))

    def test_description_required_and_limited(self):
        for description in ('', 'x' * 1025):
            self.assertTrue(any('invalid description' in i for i in self.check('name: sample-skill\ndescription: "' + description + '"')))

    def test_optional_license_and_allowed_tools_must_be_strings(self):
        issues = self.check('name: sample-skill\ndescription: valid\nlicense: [MIT]\nallowed-tools: [shell]')
        self.assertTrue(any('invalid license' in issue for issue in issues))
        self.assertTrue(any('invalid allowed-tools' in issue for issue in issues))

    def test_null_optional_fields_rejected(self):
        issues = self.check('name: sample-skill\ndescription: valid\ncompatibility: null\nmetadata: null')
        self.assertTrue(any('invalid compatibility' in issue for issue in issues))
        self.assertTrue(any('metadata must map' in issue for issue in issues))

    def test_optional_metadata_types(self):
        issues = self.check('name: sample-skill\ndescription: text\nmetadata:\n  version: 2\ncompatibility: 17')
        self.assertTrue(any('metadata must map' in i for i in issues))
        self.assertTrue(any('invalid compatibility' in i for i in issues))

    def test_required_documents_and_unknown_skills_discovered(self):
        from tools.validate import validate_repository
        self.path.write_text('---\nname: bad\ndescription: x\n---\n')
        issues = validate_repository(self.root)
        self.assertTrue(any('README.md: missing required file' in i for i in issues))
        self.assertTrue(any('name does not match' in i for i in issues))

class RepositoryIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def test_duplicate_skill_names_detected(self):
        from tools.validate import validate_repository
        for parent in ('one/shared-skill', 'two/shared-skill'):
            path = self.root / parent / 'SKILL.md'
            path.parent.mkdir(parents=True)
            path.write_text('---\nname: shared-skill\ndescription: valid\n---\n')
        self.assertTrue(any('duplicate skill name' in e for e in validate_repository(self.root)))

    def test_unrecognized_metadata_field_detected(self):
        path = self.root / 'sample-skill' / 'SKILL.md'
        path.parent.mkdir()
        path.write_text('---\nname: sample-skill\ndescription: valid\nunknown-field: x\n---\n')
        self.assertTrue(any('unexpected field' in e for e in validate_skill(path, self.root)))

class InternationalSkillTests(unittest.TestCase):
    def test_unicode_skill_name_accepted(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / 'مهارت-آزمون' / 'SKILL.md'
            path.parent.mkdir()
            path.write_text('---\nname: مهارت-آزمون\ndescription: Test a skill.\n---\n')
            self.assertEqual(validate_skill(path, root), [])

    def test_uppercase_unicode_name_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / 'École' / 'SKILL.md'
            path.parent.mkdir()
            path.write_text('---\nname: École\ndescription: valid\n---\n')
            self.assertTrue(any('invalid name' in e for e in validate_skill(path, root)))

class MarkdownLinkTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.doc = self.root / 'README.md'

    def test_missing_link_detected_and_repaired(self):
        from tools.validate import validate_markdown_links
        self.doc.write_text('[guide](docs/my%20guide.md#section)\n')
        self.assertEqual(len(validate_markdown_links(self.doc, self.root)), 1)
        (self.root / 'docs').mkdir()
        (self.root / 'docs' / 'my guide.md').touch()
        self.assertEqual(validate_markdown_links(self.doc, self.root), [])

    def test_fences_anchors_and_web_are_not_local_paths(self):
        from tools.validate import validate_markdown_links
        self.doc.write_text('[local](#heading) [web](https://example.org/a)\n```md\n[example](missing.md)\n```\n')
        self.assertEqual(validate_markdown_links(self.doc, self.root), [])

    def test_parent_escape_is_reported(self):
        from tools.validate import validate_markdown_links
        self.doc.write_text('[escape](../outside.md)\n')
        self.assertTrue(any('outside root' in e for e in validate_markdown_links(self.doc, self.root)))
