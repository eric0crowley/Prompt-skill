import multiprocessing as mp
import os
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch, MagicMock
from tools import checkpoint_store as store

def worker(path, name, barrier, queue):
    version, text = store.read(path)
    barrier.wait(timeout=10)  # force both workers to start from the same snapshot
    conflicts = 0
    while True:
        try:
            store.update(path, version, text + name + '\n', name)
            queue.put((name, conflicts))
            return
        except store.Conflict:
            conflicts += 1
            version, text = store.read(path)

def interrupted_worker(path):
    db = store.connect(path)
    db.execute('BEGIN IMMEDIATE')
    db.execute("UPDATE state SET version=version+1, content='partial' WHERE id=1")
    db.execute("INSERT INTO events(content) VALUES('partial')")
    os._exit(0)  # simulate process death before commit

class CheckpointTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = str(Path(self.tmp.name) / 'state.sqlite')
        store.initialize(self.path)

    def test_corrupt_checkpoint_is_not_overwritten(self):
        corrupt = Path(self.tmp.name) / 'corrupt.sqlite'
        corrupt.write_bytes(b'not a sqlite database')
        with self.assertRaises(sqlite3.DatabaseError): store.initialize(corrupt)
        self.assertEqual(corrupt.read_bytes(), b'not a sqlite database')

    def test_missing_checkpoint_does_not_create_database(self):
        missing = str(Path(self.tmp.name) / 'missing.sqlite')
        with self.assertRaises(sqlite3.Error): store.read(missing)
        self.assertFalse(Path(missing).exists())

    def test_read_and_events_close_connections(self):
        connections = []
        real_connect = store.connect
        def tracked(path):
            connection = MagicMock(wraps=real_connect(path))
            connections.append(connection)
            return connection
        with patch.object(store, "connect", side_effect=tracked):
            store.read(self.path)
            store.events(self.path)
        self.assertEqual(len(connections), 2)
        for connection in connections:
            connection.close.assert_called_once()

    def test_stale_update_is_rejected_without_event(self):
        store.update(self.path, 0, 'first', 'first')
        with self.assertRaises(store.Conflict):
            store.update(self.path, 0, 'lost', 'lost')
        self.assertEqual(store.read(self.path), (1, 'first'))
        self.assertEqual(store.events(self.path), ['first'])

    def test_two_processes_retry_conflict_without_lost_update(self):
        ctx = mp.get_context('spawn')
        barrier, queue = ctx.Barrier(2), ctx.Queue()
        processes = [ctx.Process(target=worker, args=(self.path, n, barrier, queue)) for n in ('A','B')]
        for p in processes: p.start()
        for p in processes:
            p.join(15)
            if p.is_alive():
                p.terminate(); p.join(); self.fail('worker timed out')
            self.assertEqual(p.exitcode, 0)
        outcomes = [queue.get(timeout=2) for _ in processes]
        self.assertGreaterEqual(sum(x[1] for x in outcomes), 1)
        version, text = store.read(self.path)
        self.assertEqual(version, 2)
        self.assertCountEqual(text.splitlines(), ['A', 'B'])
        self.assertCountEqual(store.events(self.path), ['A', 'B'])
        queue.close()

    def test_crash_before_commit_recovers_without_partial_write(self):
        ctx = mp.get_context('spawn')
        p = ctx.Process(target=interrupted_worker, args=(self.path,))
        p.start(); p.join(15)
        if p.is_alive():
            p.terminate(); p.join(); self.fail('worker timed out')
        self.assertEqual(p.exitcode, 0)
        self.assertEqual(store.read(self.path), (0, ''))
        self.assertEqual(store.events(self.path), [])
        store.update(self.path, 0, 'recovered', 'recovered')
        self.assertEqual(store.read(self.path), (1, 'recovered'))

if __name__ == '__main__':
    unittest.main()
