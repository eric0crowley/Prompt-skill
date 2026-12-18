import unittest
from tools.secret_scan import scan_text, ARCHIVE_NAMES

class SecretScanTests(unittest.TestCase):
    def test_detects_synthetic_assignment_without_printing_value(self):
        sample = 'password' + ' = ' + '"' + ('z' * 16) + '"'
        self.assertGreater(scan_text(sample), 0)

    def test_harmless_discussion_not_secret(self):
        self.assertEqual(scan_text('Never store passwords in files.'), 0)

    def test_archive_filename_detection(self):
        self.assertTrue(ARCHIVE_NAMES.search('config/example.keystore'))
        self.assertFalse(ARCHIVE_NAMES.search('src/config.py'))

if __name__ == '__main__':
    unittest.main()
