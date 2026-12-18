"""Local SQLite checkpoint and append-only event store; not a Drive adapter.

Concurrent processes must use this API against the same SQLite database on a
filesystem with working SQLite locking. A version mismatch rejects stale writes.
"""
import sqlite3
from pathlib import Path
from contextlib import closing

class Conflict(Exception):
    pass

def connect(path, *, create=False):
    uri = Path(path).resolve().as_uri() + ('?mode=rwc' if create else '?mode=rw')
    return sqlite3.connect(uri, uri=True, timeout=10, isolation_level=None)

def initialize(path):
    with closing(connect(path, create=True)) as db:
        db.executescript('''CREATE TABLE IF NOT EXISTS state (
          id INTEGER PRIMARY KEY CHECK(id = 1), version INTEGER NOT NULL, content TEXT NOT NULL);
          CREATE TABLE IF NOT EXISTS events (
          id INTEGER PRIMARY KEY AUTOINCREMENT, content TEXT NOT NULL);
          INSERT OR IGNORE INTO state(id, version, content) VALUES(1, 0, '');''')

def read(path):
    with closing(connect(path)) as db:
        return db.execute('SELECT version, content FROM state WHERE id=1').fetchone()

def update(path, expected_version, content, event):
    """Commit state and event together, or neither; raise Conflict if stale."""
    db = connect(path)
    try:
        db.execute('BEGIN IMMEDIATE')
        result = db.execute('UPDATE state SET version=version+1, content=? WHERE id=1 AND version=?',
                            (content, expected_version))
        if result.rowcount != 1:
            raise Conflict('stale checkpoint')
        db.execute('INSERT INTO events(content) VALUES(?)', (event,))
        db.execute('COMMIT')
    except BaseException:
        if db.in_transaction:
            db.execute('ROLLBACK')
        raise
    finally:
        db.close()

def events(path):
    with closing(connect(path)) as db:
        return [row[0] for row in db.execute('SELECT content FROM events ORDER BY id')]
