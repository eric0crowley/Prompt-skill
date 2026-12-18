import multiprocessing as mp
import sqlite3
import tempfile
import unittest
from pathlib import Path
from tools import task_store as tasks

def claim_worker(path, owner, barrier, queue):
    barrier.wait(timeout=10)
    try:
        tasks.claim(path, 'A', owner)
        queue.put('won')
    except tasks.TaskError:
        queue.put('lost')

class TaskStoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = str(Path(self.tmp.name) / 'tasks.sqlite')
        tasks.initialize(self.path)

    def test_rejected_submission_remains_available_across_rework(self):
        tasks.create(self.path, 'A', 'one')
        first = tasks.claim(self.path, 'A', 'worker')
        tasks.submit(self.path, 'A', 'worker', first, 'first evidence')
        with self.assertRaises(tasks.TaskError):
            tasks.reject(self.path, 'A', 'worker', 'self review forbidden')
        tasks.reject(self.path, 'A', 'reviewer', 'fix tests')
        self.assertEqual(tasks.get(self.path, 'A')['status'], 'pending')
        current = tasks.claim(self.path, 'A', 'worker')
        with self.assertRaises(tasks.TaskError):
            tasks.submit(self.path, 'A', 'worker', first, 'stale evidence')
        tasks.submit(self.path, 'A', 'worker', current, 'second evidence')
        submissions = tasks.submissions(self.path, 'A')
        self.assertEqual([s['evidence'] for s in submissions], ['first evidence', 'second evidence'])
        self.assertEqual([e['action'] for e in tasks.history(self.path, 'A')],
                         ['created', 'claimed', 'submitted', 'rejected', 'claimed', 'submitted'])

    def test_missing_database_read_does_not_create_database(self):
        missing = str(Path(self.tmp.name) / 'missing.sqlite')
        with self.assertRaises(sqlite3.Error):
            tasks.get(missing, 'A')
        self.assertFalse(Path(missing).exists())

    def test_dependency_and_independent_review_gate(self):
        tasks.create(self.path, 'A', 'first')
        tasks.create(self.path, 'B', 'second', ['A'])
        with self.assertRaises(tasks.TaskError): tasks.claim(self.path, 'B', 'bob')
        gen = tasks.claim(self.path, 'A', 'alice')
        with self.assertRaises(ValueError): tasks.submit(self.path, 'A', 'alice', gen, '  ')
        with self.assertRaises(tasks.TaskError): tasks.submit(self.path, 'A', 'bob', gen, 'test')
        tasks.submit(self.path, 'A', 'alice', gen, 'test output: pass')
        with self.assertRaises(tasks.TaskError): tasks.review(self.path, 'A', 'alice')
        with self.assertRaises(tasks.TaskError): tasks.claim(self.path, 'B', 'bob')
        tasks.review(self.path, 'A', 'bob')
        tasks.claim(self.path, 'B', 'bob')
        self.assertEqual(tasks.get(self.path, 'B')['status'], 'running')
        self.assertEqual(tasks.get(self.path, 'A')['reviewer'], 'bob')

    def test_parallel_claim_has_single_winner(self):
        tasks.create(self.path, 'A', 'one')
        ctx = mp.get_context('spawn'); barrier = ctx.Barrier(2); queue = ctx.Queue()
        ps = [ctx.Process(target=claim_worker,args=(self.path,n,barrier,queue)) for n in ('alice','bob')]
        for p in ps: p.start()
        try:
            for p in ps:
                p.join(15)
                self.assertFalse(p.is_alive())
                self.assertEqual(p.exitcode, 0)
            self.assertCountEqual([queue.get(timeout=2) for p in ps], ['won','lost'])
        finally:
            for p in ps:
                if p.is_alive(): p.terminate(); p.join()
            queue.close()

    def test_release_and_retry(self):
        tasks.create(self.path, 'A', 'one')
        gen = tasks.claim(self.path, 'A', 'alice')
        with self.assertRaises(tasks.TaskError): tasks.release(self.path, 'A', 'bob', gen)
        tasks.release(self.path, 'A', 'alice', gen)
        tasks.claim(self.path, 'A', 'bob')
        self.assertEqual(tasks.get(self.path, 'A')['owner'], 'bob')

    def test_event_history_and_failed_transition_are_atomic(self):
        tasks.create(self.path, 'A', 'one')
        gen = tasks.claim(self.path, 'A', 'alice')
        with self.assertRaises(tasks.TaskError):
            tasks.submit(self.path, 'A', 'bob', gen, 'not allowed')
        tasks.submit(self.path, 'A', 'alice', gen, 'evidence')
        tasks.review(self.path, 'A', 'reviewer')
        self.assertEqual([item['action'] for item in tasks.history(self.path, 'A')],
                         ['created', 'claimed', 'submitted', 'verified'])

    def test_event_insert_failure_rolls_back_claim(self):
        tasks.create(self.path, 'A', 'one')
        with sqlite3.connect(self.path) as db:
            db.execute("CREATE TRIGGER fail_claim BEFORE INSERT ON task_events WHEN NEW.action='claimed' BEGIN SELECT RAISE(ABORT, 'simulated'); END")
        with self.assertRaises(sqlite3.IntegrityError):
            tasks.claim(self.path, 'A', 'alice')
        self.assertEqual(tasks.get(self.path, 'A')['status'], 'pending')
        self.assertEqual([e['action'] for e in tasks.history(self.path, 'A')], ['created'])

    def test_reject_event_failure_rolls_back_and_keeps_evidence(self):
        tasks.create(self.path, 'A', 'one')
        gen = tasks.claim(self.path, 'A', 'owner')
        tasks.submit(self.path, 'A', 'owner', gen, 'keep me')
        with sqlite3.connect(self.path) as db:
            db.execute("CREATE TRIGGER fail_reject BEFORE INSERT ON task_events WHEN NEW.action='rejected' BEGIN SELECT RAISE(ABORT, 'simulated'); END")
        with self.assertRaises(sqlite3.IntegrityError):
            tasks.reject(self.path, 'A', 'reviewer', 'retry')
        self.assertEqual(tasks.get(self.path, 'A')['status'], 'submitted')
        self.assertEqual(tasks.get(self.path, 'A')['evidence'], 'keep me')
        self.assertEqual(len(tasks.submissions(self.path, 'A')), 1)

    def test_legacy_submitted_evidence_is_migrated(self):
        legacy = str(Path(self.tmp.name) / 'legacy-submitted.sqlite')
        with sqlite3.connect(legacy) as db:
            db.execute("CREATE TABLE tasks (id TEXT PRIMARY KEY, description TEXT NOT NULL, status TEXT NOT NULL, owner TEXT, evidence TEXT, reviewer TEXT)")
            db.execute("INSERT INTO tasks VALUES ('A', 'old task', 'submitted', 'worker', 'old evidence', NULL)")
        tasks.initialize(legacy)
        tasks.initialize(legacy)
        self.assertEqual([s['evidence'] for s in tasks.submissions(legacy, 'A')], ['old evidence'])
        tasks.reject(legacy, 'A', 'reviewer', 'fix')
        self.assertEqual([s['evidence'] for s in tasks.submissions(legacy, 'A')], ['old evidence'])

    def test_legacy_database_migration_preserves_task(self):
        legacy = str(Path(self.tmp.name) / 'legacy.sqlite')
        with sqlite3.connect(legacy) as db:
            db.execute("CREATE TABLE tasks (id TEXT PRIMARY KEY, description TEXT NOT NULL, status TEXT NOT NULL, owner TEXT, evidence TEXT, reviewer TEXT)")
            db.execute("INSERT INTO tasks VALUES ('A', 'old task', 'pending', NULL, NULL, NULL)")
        tasks.initialize(legacy)
        self.assertEqual(tasks.get(legacy, 'A')['description'], 'old task')
        self.assertEqual(tasks.claim(legacy, 'A', 'alice'), 1)
        tasks.initialize(legacy)
        self.assertEqual(tasks.get(legacy, 'A')['generation'], 1)

    def test_old_claim_cannot_submit_after_release_and_reclaim(self):
        tasks.create(self.path, 'A', 'one')
        old = tasks.claim(self.path, 'A', 'alice')
        tasks.release(self.path, 'A', 'alice', old)
        current = tasks.claim(self.path, 'A', 'alice')
        self.assertNotEqual(old, current)
        with self.assertRaises(tasks.TaskError):
            tasks.submit(self.path, 'A', 'alice', old, 'stale result')
        tasks.submit(self.path, 'A', 'alice', current, 'fresh result')
        self.assertEqual(tasks.get(self.path, 'A')['evidence'], 'fresh result')

    def test_missing_duplicate_and_invalid_dependencies(self):
        with self.assertRaises(tasks.TaskError): tasks.create(self.path, 'B', 'two', ['A'])
        self.assertRaises(tasks.TaskError, tasks.get, self.path, 'B')
        tasks.create(self.path, 'A', 'one')
        with self.assertRaises(tasks.TaskError): tasks.create(self.path, 'A', 'again')
        with self.assertRaises(ValueError): tasks.create(self.path, 'B', 'two', ['A','A'])
        with self.assertRaises(ValueError): tasks.create(self.path, 'B', 'two', ['B'])

if __name__ == '__main__': unittest.main()
