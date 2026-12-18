"""Experimental local task coordination; not an agent runner or security boundary.

SQLite serializes cooperating processes. Agent and reviewer names are caller
assertions, not authenticated identities. No tools or remote services are run.
"""
import sqlite3
from contextlib import closing, contextmanager

class TaskError(Exception):
    pass

def _text(value, name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f'{name} must be nonempty text')
    return value.strip()

def connect(path):
    db = sqlite3.connect(path, timeout=10, isolation_level=None)
    db.execute('PRAGMA foreign_keys = ON')
    return db

@contextmanager
def transaction(path):
    with closing(connect(path)) as db:
        db.execute('BEGIN IMMEDIATE')
        try:
            yield db
            db.execute('COMMIT')
        except BaseException:
            if db.in_transaction:
                db.execute('ROLLBACK')
            raise

def initialize(path):
    with closing(connect(path)) as db:
        db.executescript('''
        CREATE TABLE IF NOT EXISTS tasks (
          id TEXT PRIMARY KEY, description TEXT NOT NULL,
          status TEXT NOT NULL CHECK(status IN ('pending','running','submitted','verified')),
          owner TEXT, evidence TEXT, reviewer TEXT);
        CREATE TABLE IF NOT EXISTS dependencies (
          task TEXT NOT NULL REFERENCES tasks(id), dependency TEXT NOT NULL REFERENCES tasks(id),
          PRIMARY KEY(task, dependency), CHECK(task != dependency));
        ''')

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

def claim(path, task_id, owner):
    task_id, owner = _text(task_id, 'task_id'), _text(owner, 'owner')
    with transaction(path) as db:
        result = db.execute('''UPDATE tasks SET status='running', owner=? WHERE id=? AND status='pending'
          AND NOT EXISTS (SELECT 1 FROM dependencies d JOIN tasks t ON t.id=d.dependency
                          WHERE d.task=tasks.id AND t.status != 'verified')''', (owner,task_id))
        if result.rowcount != 1:
            raise TaskError('task unavailable or dependencies unverified')

def submit(path, task_id, owner, evidence):
    task_id, owner, evidence = _text(task_id, 'task_id'), _text(owner, 'owner'), _text(evidence, 'evidence')
    with transaction(path) as db:
        result = db.execute("UPDATE tasks SET status='submitted', evidence=? WHERE id=? AND status='running' AND owner=?", (evidence,task_id,owner))
        if result.rowcount != 1:
            raise TaskError('task not owned or not running')

def review(path, task_id, reviewer):
    task_id, reviewer = _text(task_id, 'task_id'), _text(reviewer, 'reviewer')
    with transaction(path) as db:
        result = db.execute("UPDATE tasks SET status='verified', reviewer=? WHERE id=? AND status='submitted' AND owner != ? AND length(trim(evidence)) > 0", (reviewer,task_id,reviewer))
        if result.rowcount != 1:
            raise TaskError('task not submitted or reviewer is owner')

def release(path, task_id, owner):
    """Release a running task; no evidence or completed state is overwritten."""
    task_id, owner = _text(task_id, 'task_id'), _text(owner, 'owner')
    with transaction(path) as db:
        result = db.execute("UPDATE tasks SET status='pending', owner=NULL WHERE id=? AND status='running' AND owner=?", (task_id,owner))
        if result.rowcount != 1:
            raise TaskError('task not owned or not running')

def get(path, task_id):
    task_id = _text(task_id, 'task_id')
    with closing(connect(path)) as db:
        row = db.execute('SELECT id,description,status,owner,evidence,reviewer FROM tasks WHERE id=?',(task_id,)).fetchone()
    if row is None:
        raise TaskError('task not found')
    return dict(zip(('id','description','status','owner','evidence','reviewer'),row))
