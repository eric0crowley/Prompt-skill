import tempfile
import unittest
import zipfile
from pathlib import Path
from tools.archive_scan import scan_archive

class ArchiveScanTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.archive = Path(self.tmp.name) / 'fixture.zip'

    def make(self, members):
        with zipfile.ZipFile(self.archive, 'w', compression=zipfile.ZIP_DEFLATED) as z:
            for name, value in members:
                z.writestr(name, value)

    def test_detects_candidates_and_report_names_without_extracting(self):
        synthetic = 'password' + ' = "' + ('z' * 16) + '"'
        self.make([('notes.txt', synthetic), ('folder/XP-REPORT.md', 'example'),
                   ('secret.env', 'not a recognized name')])
        result = scan_archive(self.archive)
        self.assertEqual(result['candidate_text_members'], 1)
        self.assertEqual(result['xp_report_names'], 1)
        self.assertFalse((Path(self.tmp.name) / 'notes.txt').exists())
        self.assertNotIn(synthetic, str(result))

    def test_size_limits_and_nested_archives_are_counted_as_skips(self):
        self.make([('large.txt', 'x' * 1000), ('nested.zip', 'not inspected'), ('file.bin', b'\x00')])
        result = scan_archive(self.archive, max_member=100)
        self.assertEqual(result['skipped_limit'], 1)
        self.assertEqual(result['skipped_nontext'], 2)
        self.assertEqual(result['text_members'], 0)

    def test_total_budget_and_member_limit(self):
        self.make([('one.txt', 'abcde'), ('two.txt', '12345'), ('three.txt', 'xyz')])
        result = scan_archive(self.archive, max_total=6, max_members=2)
        self.assertEqual(result['text_members'], 1)
        self.assertEqual(result['skipped_limit'], 2)

    def test_invalid_utf8_is_reported_not_ignored(self):
        self.make([('document.txt', b'\xff\xfe')])
        result = scan_archive(self.archive)
        self.assertEqual(result['skipped_unreadable'], 1)
        self.assertEqual(result['text_members'], 0)

    def test_bad_limits_are_rejected(self):
        self.make([])
        with self.assertRaises(ValueError): scan_archive(self.archive, max_total=-1)

    def test_invalid_zip_fails_closed(self):
        self.archive.write_bytes(b'not a zip')
        with self.assertRaises(zipfile.BadZipFile): scan_archive(self.archive)
