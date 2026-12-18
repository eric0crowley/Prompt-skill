import multiprocessing as mp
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

    def test_dependency_and_independent_review_gate(self):
        tasks.create(self.path, 'A', 'first')
        tasks.create(self.path, 'B', 'second', ['A'])
        with self.assertRaises(tasks.TaskError): tasks.claim(self.path, 'B', 'bob')
        tasks.claim(self.path, 'A', 'alice')
        with self.assertRaises(ValueError): tasks.submit(self.path, 'A', 'alice', '  ')
        with self.assertRaises(tasks.TaskError): tasks.submit(self.path, 'A', 'bob', 'test')
        tasks.submit(self.path, 'A', 'alice', 'test output: pass')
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
        tasks.claim(self.path, 'A', 'alice')
        with self.assertRaises(tasks.TaskError): tasks.release(self.path, 'A', 'bob')
        tasks.release(self.path, 'A', 'alice')
        tasks.claim(self.path, 'A', 'bob')
        self.assertEqual(tasks.get(self.path, 'A')['owner'], 'bob')

    def test_missing_duplicate_and_invalid_dependencies(self):
        with self.assertRaises(tasks.TaskError): tasks.create(self.path, 'B', 'two', ['A'])
        self.assertRaises(tasks.TaskError, tasks.get, self.path, 'B')
        tasks.create(self.path, 'A', 'one')
        with self.assertRaises(tasks.TaskError): tasks.create(self.path, 'A', 'again')
        with self.assertRaises(ValueError): tasks.create(self.path, 'B', 'two', ['A','A'])
        with self.assertRaises(ValueError): tasks.create(self.path, 'B', 'two', ['B'])

if __name__ == '__main__': unittest.main()
