"""Two-process demo of a fixed prepare -> review pipeline, not an agent runtime."""
import multiprocessing as mp
import queue
import time

def _prepare(inbox, outbox):
    task = inbox.get()
    outbox.put({'task_id': task['task_id'], 'prepared': task['text'].strip()})

def _review(inbox, outbox):
    task = inbox.get()
    outbox.put({'task_id': task['task_id'], 'prepared': task['prepared'],
                'status': 'done' if task['prepared'] else 'rejected'})

def run_pipeline(task_id, text, timeout=5.0):
    """Run one bounded task through two processes; no tools or LLMs are invoked."""
    if not isinstance(task_id, str) or not task_id.strip() or not isinstance(text, str):
        raise ValueError('task_id must be nonempty and text must be a string')
    if timeout <= 0:
        raise ValueError('timeout must be positive')
    ctx = mp.get_context('spawn')
    inbox, handoff, outbox = (ctx.Queue() for _ in range(3))
    processes = [ctx.Process(target=_prepare, args=(inbox, handoff)),
                 ctx.Process(target=_review, args=(handoff, outbox))]
    deadline = time.monotonic() + timeout
    started = []
    try:
        for p in processes:
            p.start(); started.append(p)
        inbox.put({'task_id': task_id, 'text': text})
        try:
            result = outbox.get(timeout=max(0, deadline - time.monotonic()))
        except queue.Empty as exc:
            raise TimeoutError('pipeline did not finish') from exc
        for p in started:
            p.join(max(0, deadline - time.monotonic()))
            if p.is_alive():
                raise TimeoutError('pipeline worker did not exit')
            if p.exitcode != 0:
                raise RuntimeError('pipeline worker failed')
        return result
    finally:
        for p in started:
            if p.is_alive():
                p.terminate(); p.join()
        for q in (inbox, handoff, outbox):
            q.cancel_join_thread(); q.close()
