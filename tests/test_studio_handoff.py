import copy
import json
import subprocess
import sys
from pathlib import Path
import unittest
from tools.studio_handoff import validate


def example():
    return {'task_id':'T-1', 'sender':'worker-a', 'receiver':'worker-b',
            'base_sha':'a'*40, 'result_sha':'b'*40, 'changed_files':['client/ui.py'],
            'contracts':['auth/v1'], 'tests':[{'command':'unit tests', 'outcome':'passed'}],
            'remaining':'none', 'blockers':'none', 'requested_action':'review',
            'delivery_status':'prepared'}


class HandoffTests(unittest.TestCase):
    def test_valid_and_empty_lists(self):
        self.assertEqual(validate(example()), [])
        obj = example(); obj['contracts'] = []; obj['tests'] = []
        self.assertEqual(validate(obj), [])

    def test_bundled_example_and_cli(self):
        path = Path(__file__).resolve().parents[1] / 'skills/agent-workflows/multi-agent-studio/examples/handoff.json'
        self.assertEqual(validate(json.loads(path.read_text())), [])
        result = subprocess.run([sys.executable, '-m', 'tools.studio_handoff', str(path)],
                                capture_output=True, text=True, timeout=5)
        self.assertEqual(result.returncode, 0)
        self.assertIn('no delivery or identity verified', result.stdout)

    def test_require_evidence_at_each_later_state(self):
        obj = example(); obj['delivery_status'] = 'published'
        self.assertTrue(validate(obj))
        obj['record_reference'] = 'issue #12'; self.assertEqual(validate(obj), [])
        obj['delivery_status'] = 'acknowledged'; self.assertTrue(validate(obj))
        obj['ack_reference'] = 'comment #13'; self.assertEqual(validate(obj), [])
        obj['delivery_status'] = 'acted_on'; self.assertTrue(validate(obj))
        obj['action_reference'] = 'review #14'; self.assertEqual(validate(obj), [])

    def test_invalid_fields_and_shapes(self):
        for field, value in [('base_sha','main'), ('changed_files',['../outside']),
                             ('tests',[{'command':'x','outcome':'maybe'}]),
                             ('delivery_status','verified'), ('task_id','  '), ('contracts', 'x')]:
            with self.subTest(field=field):
                obj = copy.deepcopy(example()); obj[field] = value
                self.assertTrue(validate(obj))
        obj = example(); obj['unexpected'] = 'x'; self.assertTrue(validate(obj))
        self.assertTrue(validate([]))
