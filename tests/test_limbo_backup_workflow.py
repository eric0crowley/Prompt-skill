"""Regression checks for the LimboAI Drive-equivalence gate."""
import hashlib
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class LimboBackupWorkflowTests(unittest.TestCase):
    def test_preserved_archive_matches_verified_source(self):
        path = ROOT / 'archives/drive-snapshots/packages/godot-game-development/drive-archive/07-limboai-v1.9.0-godot48.zip'
        self.assertEqual(path.stat().st_size, 22272765)
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),
                         'c518d61e2d9e4e8a1224eb2f92181af6ad3f4f407948db5b584e9c1cc435da53')
        with zipfile.ZipFile(path) as archive:
            self.assertEqual(len(archive.infolist()), 320)
            self.assertIsNone(archive.testzip())

    def test_upstream_candidate_is_gated_before_publish(self):
        text = (ROOT / '.github/workflows/drive-limbo-backup.yml').read_text()
        download = text.index('gh release download v1.9.0 --repo limbonaut/limboai')
        checksum = text.index('b92838d91d2b9c359226eef6a085894c')
        publish = text.index('git push origin')
        self.assertLess(download, checksum)
        self.assertLess(checksum, publish)
        self.assertIn('limboai+v1.9.0.gdextension-4.8.zip', text)
        self.assertIn('22272765', text)
        self.assertIn('md5sum -c', text)
        self.assertIn('z.testzip()', text)
        self.assertIn('test ! -e "$target"', text)
        self.assertIn('test "$(git rev-parse HEAD)" = "$GITHUB_SHA"', text)


if __name__ == '__main__':
    unittest.main()
