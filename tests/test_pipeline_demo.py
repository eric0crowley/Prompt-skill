import unittest
from tools.pipeline_demo import run_pipeline

class PipelineTests(unittest.TestCase):
    def test_two_processes_exchange_task_and_review(self):
        self.assertEqual(run_pipeline('task-1', ' hello '),
                         {'task_id': 'task-1', 'prepared': 'hello', 'status': 'done'})

    def test_empty_task_is_rejected(self):
        self.assertEqual(run_pipeline('task-2', '   ')['status'], 'rejected')

    def test_timeout_stops_workers(self):
        with self.assertRaises(TimeoutError):
            run_pipeline("slow", "x" * 1000000, timeout=0.001)

    def test_invalid_inputs(self):
        for task, text, timeout in [('', 'x', 2), ('a', None, 2), ('a', 'x', 0)]:
            with self.subTest(task=task, text=text, timeout=timeout):
                with self.assertRaises(ValueError): run_pipeline(task, text, timeout)

if __name__ == '__main__':
    unittest.main()
