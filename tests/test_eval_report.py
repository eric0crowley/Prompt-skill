import unittest
from tools.eval_report import report, load_json

class ReportTests(unittest.TestCase):
    def setUp(self):
        self.data = {'planned': [{'task': 'a', 'trial': 1}, {'task': 'b', 'trial': 1}, {'task': 'c', 'trial': 1}], 'results': [
            {'task': 'a', 'trial': 1, 'arm': 'baseline', 'status': 'scored', 'success': False},
            {'task': 'a', 'trial': 1, 'arm': 'candidate', 'status': 'scored', 'success': True},
            {'task': 'b', 'trial': 1, 'arm': 'baseline', 'status': 'invalid'},
            {'task': 'c', 'trial': 1, 'arm': 'baseline', 'status': 'scored', 'success': True}]}

    def test_missing_and_invalid_not_conflated(self):
        out = report(self.data)
        self.assertEqual(out['pairs']['scored'], 1)
        self.assertEqual(out['pairs']['missing'], 2)
        self.assertEqual(out['arms']['baseline']['invalid'], 1)
        self.assertEqual(out['arms']['candidate']['missing'], 2)
        self.assertEqual(out['paired_difference'], 1.0)

    def test_no_score_means_null(self):
        self.data['results'] = []
        self.assertIsNone(report(self.data)['paired_difference'])

    def test_rejects_invalid(self):
        for entry in [self.data['results'][0], {'task':'z', 'trial':1, 'arm':'baseline', 'status':'invalid'},
                      {'task':'b', 'trial':1, 'arm':'candidate', 'status':'scored', 'success':1},
                      {'task':'b', 'trial':1, 'arm':'candidate', 'status':'invalid', 'success':False}]:
            with self.subTest(entry=entry), self.assertRaises(ValueError):
                report({'planned':self.data['planned'], 'results':self.data['results'] + [entry]})

    def test_duplicate_json_keys_rejected(self):
        with self.assertRaises(ValueError):
            load_json('{"planned": [], "planned": [], "results": []}')
