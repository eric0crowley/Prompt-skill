"""Experimental local task coordination; not an agent runner or security boundary.

SQLite serializes cooperating processes. Agent and reviewer names are caller
assertions, not authenticated identities. No tools or remote services are run.
"""
import sqlite3
from pathlib import Path
from contextlib import closing, contextmanager

class TaskError(Exception):
    pass

def _text(value, name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f'{name} must be nonempty text')
    return value.strip()

def connect(path, *, create=False):
    uri = Path(path).resolve().as_uri() + ('?mode=rwc' if create else '?mode=rw')
    db = sqlite3.connect(uri, uri=True, timeout=10, isolation_level=None)
    db.execute('PRAGMA foreign_keys = ON')
    return db

@contextmanager
def transaction(path, *, create=False):
    with closing(connect(path, create=create)) as db:
        db.execute('BEGIN IMMEDIATE')
        try:
            yield db
            db.execute('COMMIT')
        except BaseException:
            if db.in_transaction:
                db.execute('ROLLBACK')
            raise

def initialize(path):
    with transaction(path, create=True) as db:
        db.execute("""CREATE TABLE IF NOT EXISTS tasks (
          id TEXT PRIMARY KEY, description TEXT NOT NULL,
          status TEXT NOT NULL CHECK(status IN ('pending','running','submitted','verified')),
          owner TEXT, evidence TEXT, reviewer TEXT, generation INTEGER NOT NULL DEFAULT 0)""")
        db.execute("""CREATE TABLE IF NOT EXISTS dependencies (
          task TEXT NOT NULL REFERENCES tasks(id), dependency TEXT NOT NULL REFERENCES tasks(id),
          PRIMARY KEY(task, dependency), CHECK(task != dependency))""")
        db.execute("""CREATE TABLE IF NOT EXISTS task_events (
          seq INTEGER PRIMARY KEY AUTOINCREMENT, task_id TEXT NOT NULL REFERENCES tasks(id),
          action TEXT NOT NULL, actor TEXT, generation INTEGER,
          created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)""")
        db.execute("""CREATE TABLE IF NOT EXISTS task_submissions (
          seq INTEGER PRIMARY KEY AUTOINCREMENT, task_id TEXT NOT NULL REFERENCES tasks(id),
          owner TEXT NOT NULL, generation INTEGER NOT NULL, evidence TEXT NOT NULL,
          created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP, UNIQUE(task_id, generation))""")
        event_columns = {row[1] for row in db.execute('PRAGMA table_info(task_events)')}
        if 'detail' not in event_columns:
            db.execute('ALTER TABLE task_events ADD COLUMN detail TEXT')
        # Serialize migration so concurrent initializers cannot both alter the table.
        columns = {row[1] for row in db.execute('PRAGMA table_info(tasks)')}
        if 'generation' not in columns:
            db.execute('ALTER TABLE tasks ADD COLUMN generation INTEGER NOT NULL DEFAULT 0')
        # Preserve the most recent evidence of pre-submission-history databases.
        db.execute("""INSERT OR IGNORE INTO task_submissions(task_id,owner,generation,evidence)
          SELECT id,owner,generation,evidence FROM tasks WHERE owner IS NOT NULL AND evidence IS NOT NULL""")

def create(path, task_id, description, dependencies=()):
    task_id = _text(task_id, 'task_id')
    description = _text(description, 'description')
    if isinstance(dependencies, (str, bytes)):
        raise ValueError('dependencies must be an iterable of task ids')
    dependencies = [_text(d, 'dependency') for d in dependencies]
    if task_id in dependencies or len(set(dependencies)) != len(dependencies):
        raise ValueError('self or duplicate dependency')
    with transaction(path) as db:
        if db.execute('SELECT 1 FROM tasks WHERE id=?', (task_id,)).fetchone():
            raise TaskError('task already exists')
        for dep in dependencies:
            if not db.execute('SELECT 1 FROM tasks WHERE id=?', (dep,)).fetchone():
                raise TaskError('dependency not found')
        db.execute("INSERT INTO tasks(id,description,status) VALUES (?,?,'pending')", (task_id,description))
        db.executemany('INSERT INTO dependencies(task,dependency) VALUES (?,?)', ((task_id,d) for d in dependencies))
        db.execute("INSERT INTO task_events(task_id,action) VALUES (?, 'created')", (task_id,))

def claim(path, task_id, owner):
    task_id, owner = _text(task_id, 'task_id'), _text(owner, 'owner')
    with transaction(path) as db:
        result = db.execute('''UPDATE tasks SET status='running', owner=?, generation=generation+1 WHERE id=? AND status='pending'
          AND NOT EXISTS (SELECT 1 FROM dependencies d JOIN tasks t ON t.id=d.dependency
                          WHERE d.task=tasks.id AND t.status != 'verified')''', (owner,task_id))
        if result.rowcount != 1:
            raise TaskError('task unavailable or dependencies unverified')
        generation = db.execute('SELECT generation FROM tasks WHERE id=?', (task_id,)).fetchone()[0]
        db.execute("INSERT INTO task_events(task_id,action,actor,generation) VALUES (?, 'claimed', ?, ?)", (task_id, owner, generation))
        return generation

def submit(path, task_id, owner, generation, evidence):
    task_id, owner, evidence = _text(task_id, 'task_id'), _text(owner, 'owner'), _text(evidence, 'evidence')
    with transaction(path) as db:
        result = db.execute("UPDATE tasks SET status='submitted', evidence=? WHERE id=? AND status='running' AND owner=? AND generation=?", (evidence,task_id,owner,generation))
        if result.rowcount != 1:
            raise TaskError('task not owned or not running')
        db.execute('INSERT INTO task_submissions(task_id,owner,generation,evidence) VALUES (?,?,?,?)', (task_id, owner, generation, evidence))
        db.execute("INSERT INTO task_events(task_id,action,actor,generation) VALUES (?, 'submitted', ?, ?)", (task_id, owner, generation))

def review(path, task_id, reviewer):
    task_id, reviewer = _text(task_id, 'task_id'), _text(reviewer, 'reviewer')
    with transaction(path) as db:
        result = db.execute("UPDATE tasks SET status='verified', reviewer=? WHERE id=? AND status='submitted' AND owner != ? AND length(trim(evidence)) > 0", (reviewer,task_id,reviewer))
        if result.rowcount != 1:
            raise TaskError('task not submitted or reviewer is owner')
        db.execute("INSERT INTO task_events(task_id,action,actor) VALUES (?, 'verified', ?)", (task_id, reviewer))

def reject(path, task_id, reviewer, reason):
    """Return a submitted task to the queue; keep every submitted evidence record."""
    task_id, reviewer, reason = _text(task_id, 'task_id'), _text(reviewer, 'reviewer'), _text(reason, 'reason')
    with transaction(path) as db:
        row = db.execute("SELECT generation FROM tasks WHERE id=? AND status='submitted' AND owner != ?", (task_id, reviewer)).fetchone()
        if row is None:
            raise TaskError('task not submitted or reviewer is owner')
        db.execute("UPDATE tasks SET status='pending', owner=NULL, evidence=NULL, reviewer=NULL WHERE id=?", (task_id,))
        db.execute("INSERT INTO task_events(task_id,action,actor,generation,detail) VALUES (?, 'rejected', ?, ?, ?)", (task_id, reviewer, row[0], reason))

def release(path, task_id, owner, generation):
    """Release a running task; no evidence or completed state is overwritten."""
    task_id, owner = _text(task_id, 'task_id'), _text(owner, 'owner')
    with transaction(path) as db:
        result = db.execute("UPDATE tasks SET status='pending', owner=NULL WHERE id=? AND status='running' AND owner=? AND generation=?", (task_id,owner,generation))
        if result.rowcount != 1:
            raise TaskError('task not owned or not running')
        db.execute("INSERT INTO task_events(task_id,action,actor,generation) VALUES (?, 'released', ?, ?)", (task_id, owner, generation))

def get(path, task_id):
    task_id = _text(task_id, 'task_id')
    with closing(connect(path)) as db:
        row = db.execute('SELECT id,description,status,owner,evidence,reviewer,generation FROM tasks WHERE id=?',(task_id,)).fetchone()
    if row is None:
        raise TaskError('task not found')
    return dict(zip(('id','description','status','owner','evidence','reviewer','generation'),row))


def history(path, task_id):
    """Return API-generated events in order; direct SQL can alter the log."""
    task_id = _text(task_id, 'task_id')
    with closing(connect(path)) as db:
        rows = db.execute('SELECT seq,action,actor,generation,created_at,detail FROM task_events WHERE task_id=? ORDER BY seq', (task_id,)).fetchall()
    return [dict(zip(('seq','action','actor','generation','created_at','detail'), row)) for row in rows]


def submissions(path, task_id):
    """Return evidence history; it contains untrusted, potentially sensitive text."""
    task_id = _text(task_id, 'task_id')
    with closing(connect(path)) as db:
        rows = db.execute('SELECT seq,owner,generation,evidence,created_at FROM task_submissions WHERE task_id=? ORDER BY seq', (task_id,)).fetchall()
    return [dict(zip(('seq','owner','generation','evidence','created_at'), row)) for row in rows]
