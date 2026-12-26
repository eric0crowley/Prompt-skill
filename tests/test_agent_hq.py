import copy
import json
import os
import subprocess
import sys
import tempfile
import unittest
import uuid
from pathlib import Path
from tools.agent_hq import validate, init_workspace, publish_local, read_local, overview_local, HQError


def message(author='engineer', kind='ENGINEERING_REPORT', related=None):
    return {'schema_version': 1, 'message_id': str(uuid.uuid4()), 'project_id':'demo',
            'task_id':'TASK-1', 'author_id':author, 'author_role':'engineer',
            'timestamp':'2026-12-18T12:00:00Z', 'type':kind, 'status':'final',
            'related_messages':related or [], 'facts':['Example only'],
            'assumptions':[], 'opinions':[], 'evidence':[], 'verification':'unverified',
            'task_owner':'engineer', 'task_status':'in_progress',
            'code':{'repository':'example/repo', 'branch':'feature', 'commit':'a'*40}}


class AgentHQTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / 'hq'; init_workspace(self.root)

    def test_two_writers_read_reply_and_no_overwrite(self):
        a = message(); publish_local(self.root, a)
        b = message('qa', 'REVIEW_RESPONSE', [a['message_id']]); b['author_role'] = 'qa'
        publish_local(self.root, b)
        self.assertEqual(read_local(self.root, b['message_id'])['related_messages'], [a['message_id']])
        self.assertEqual(read_local(self.root, a['message_id']), a)
        with self.assertRaises(HQError): publish_local(self.root, copy.deepcopy(a))
        self.assertEqual(read_local(self.root, a['message_id']), a)

    def test_parallel_processes_collision_never_overwrites(self):
        a = message(); b = message('qa'); b['message_id'] = a['message_id']
        paths = [Path(self.tmp.name)/'a.json', Path(self.tmp.name)/'b.json']
        for p, obj in zip(paths, (a,b)): p.write_text(json.dumps(obj))
        ps = [subprocess.Popen([sys.executable, '-m', 'tools.agent_hq', 'stage', str(self.root), str(p)],
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) for p in paths]
        for p in ps: p.communicate(timeout=10)
        self.assertEqual(sorted(p.returncode for p in ps), [0, 2])
        self.assertIn(read_local(self.root, a['message_id']), (a,b))

    def test_invalid_fields_and_missing_response_reference(self):
        original = message()
        cases = [('message_id','../../foo'), ('timestamp','tomorrow'), ('code',{'branch':'main','commit':'main','repository':'x'}),
                 ('type','made_up'), ('type',[]), ('verification',[]), ('task_status',{}),
                 ('evidence',[{'reference':'x','status':[]}]), ('verification','proved'), ('facts','string'), ('status','sent')]
        for field, value in cases:
            with self.subTest(field=field):
                m = copy.deepcopy(original); m[field] = value
                self.assertTrue(validate(m))
        reply = message('qa', 'REVIEW_RESPONSE', [str(uuid.uuid4())]); reply['author_role'] = 'qa'
        with self.assertRaises(HQError): publish_local(self.root, reply)

    def test_cli_demo_two_separate_processes(self):
        examples = Path(__file__).resolve().parents[1] / 'skills/agent-workflows/multi-agent-studio/agent-hq/examples'
        for name in ('engineering.json', 'qa-response.json'):
            p = subprocess.run([sys.executable, '-m', 'tools.agent_hq', 'stage', str(self.root), str(examples / name)],
                               capture_output=True, text=True, timeout=10)
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertIn('not synchronized or acknowledged', p.stdout)
        response = json.loads((examples / 'qa-response.json').read_text())
        p = subprocess.run([sys.executable, '-m', 'tools.agent_hq', 'read', str(self.root), response['message_id']],
                           capture_output=True, text=True, timeout=10)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(json.loads(p.stdout), response)

    def test_corrupted_and_duplicate_json_never_read_as_valid(self):
        m = message(); path = self.root / 'messages' / (m['message_id'] + '.json')
        path.write_text('{"schema_version": 1, "schema_version": 1}')
        with self.assertRaises(HQError): read_local(self.root, m['message_id'])
        path.write_text('{')
        with self.assertRaises(HQError): read_local(self.root, m['message_id'])
        path.unlink()
        path.symlink_to('/etc/passwd')
        with self.assertRaises(HQError): read_local(self.root, m['message_id'])

    def test_project_task_and_self_review_must_not_be_conflated(self):
        a = message(); publish_local(self.root, a)
        for mutate in ('project', 'task', 'same_author'):
            b = message('qa', 'REVIEW_RESPONSE', [a['message_id']]); b['author_role']='qa'
            if mutate == 'project': b['project_id']='other'
            if mutate == 'task': b['task_id']='TASK-2'
            if mutate == 'same_author': b['author_id']=a['author_id']
            with self.subTest(mutate=mutate), self.assertRaises(HQError): publish_local(self.root,b)

    def test_review_must_reference_same_code_revision(self):
        a = message(); publish_local(self.root, a)
        b = message('qa', 'REVIEW_RESPONSE', [a['message_id']]); b['author_role'] = 'qa'
        b['code']['commit'] = 'c' * 40
        with self.assertRaises(HQError): publish_local(self.root, b)
        b['code'] = None
        with self.assertRaises(HQError): publish_local(self.root, b)
        b['code'] = copy.deepcopy(a['code'])
        publish_local(self.root, b)

    def test_completion_requires_separate_review_record_and_evidence(self):
        a = message(); publish_local(self.root, a)
        done = message('engineer', 'TASK_COMPLETED', [a['message_id']])
        done['task_status'] = 'done'; done['verification'] = 'verified'
        with self.assertRaises(HQError): publish_local(self.root, done)
        review = message('qa', 'REVIEW_RESPONSE', [a['message_id']]); review['author_role'] = 'qa'
        review['verification'] = 'verified'
        review['evidence'] = [{'reference':'synthetic-review', 'status':'verified'}]
        publish_local(self.root, review)
        done['related_messages'] = [review['message_id']]
        with self.assertRaises(HQError): publish_local(self.root, done)
        done['evidence'] = [{'reference': 'synthetic-check', 'status': 'verified'}]
        publish_local(self.root, done)

    def test_overview_reports_multiple_owners_without_guessing_winner(self):
        a = message(); publish_local(self.root, a)
        b = message('qa', 'PROGRESS_UPDATE'); b['task_owner'] = 'other-worker'
        publish_local(self.root, b)
        view = overview_local(self.root)
        self.assertEqual(view['messages'], 2)
        self.assertEqual(view['tasks'][0]['observed_owners'], ['engineer', 'other-worker'])
        self.assertTrue(view['tasks'][0]['needs_coordinator_review'])
        self.assertNotIn('current_owner', view['tasks'][0])
        (self.root / 'messages' / '.pending-example').write_text('unfinished')
        self.assertEqual(overview_local(self.root)['pending_files'], 1)

    def test_overview_fails_closed_on_corrupt_json(self):
        (self.root / 'messages' / 'not-a-uuid.json').write_text('{}')
        with self.assertRaises(HQError): overview_local(self.root)

    def test_non_task_report_and_init_safety(self):
        m = message(); m['task_id'] = None; m['task_owner'] = None; m['task_status'] = None; m['code'] = None
        publish_local(self.root, m); self.assertEqual(read_local(self.root, m['message_id']), m)
        with self.assertRaises(FileExistsError): init_workspace(self.root)
        self.assertEqual(read_local(self.root, m['message_id']), m)
        with self.assertRaises(HQError): read_local(self.root, '../bad')
