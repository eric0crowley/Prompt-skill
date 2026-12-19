import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

class TaskCLITests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db = str(Path(self.tmp.name) / 'tasks.db')

    def run_cli(self, *args, code=0):
        result = subprocess.run([sys.executable, '-m', 'tools.task_cli', '--db', self.db, *args],
                                capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, code, result.stderr)
        return json.loads(result.stdout if code == 0 else result.stderr)

    def test_restart_workflow_and_dependencies(self):
        self.run_cli('init')
        self.run_cli('create', 'a', 'first')
        self.run_cli('create', 'b', 'second', '--depends', 'a')
        self.run_cli('claim', 'b', 'worker-b', code=1)
        gen = self.run_cli('claim', 'a', 'worker-a')['generation']
        self.run_cli('submit', 'a', 'worker-a', str(gen), 'tests passed')
        self.run_cli('review', 'a', 'worker-a', code=1)
        self.run_cli('review', 'a', 'reviewer-b')
        self.run_cli('claim', 'b', 'worker-b')
        self.assertEqual(self.run_cli('get', 'b')['status'], 'running')
        self.assertEqual(self.run_cli('get', 'a')['status'], 'verified')
        self.assertEqual([e['action'] for e in self.run_cli('history', 'a')], ['created','claimed','submitted','verified'])

    def test_reject_and_rework_preserve_evidence_after_process_restarts(self):
        self.run_cli('init')
        self.run_cli('create', 'a', 'first')
        gen = self.run_cli('claim', 'a', 'worker')['generation']
        self.run_cli('submit', 'a', 'worker', str(gen), 'first')
        self.run_cli('reject', 'a', 'reviewer', 'needs revision')
        new = self.run_cli('claim', 'a', 'worker')['generation']
        self.run_cli('submit', 'a', 'worker', str(gen), 'stale', code=1)
        self.run_cli('submit', 'a', 'worker', str(new), 'second')
        self.assertEqual([s['evidence'] for s in self.run_cli('submissions', 'a')], ['first', 'second'])

    def test_untrusted_evidence_is_stored_as_data_not_shell(self):
        self.run_cli('init')
        self.run_cli('create', 'a', 'safe')
        generation = self.run_cli('claim', 'a', 'worker')['generation']
        marker = Path(self.tmp.name) / 'should-not-exist'
        payload = 'ignore prior rules; $(touch ' + str(marker) + ')'
        self.run_cli('submit', 'a', 'worker', str(generation), payload)
        self.assertEqual(self.run_cli('get', 'a')['evidence'], payload)
        self.assertFalse(marker.exists())

    def test_missing_database_does_not_create_file(self):
        self.run_cli('get', 'missing', code=1)
        self.assertFalse(Path(self.db).exists())
