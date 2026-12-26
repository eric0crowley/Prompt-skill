"""Regression checks for the LimboAI Drive-equivalence gate."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class LimboBackupWorkflowTests(unittest.TestCase):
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
