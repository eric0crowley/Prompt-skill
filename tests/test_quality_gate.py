import copy
import unittest
from tools.quality_gate import check


def completed():
    return {'state':'qa_passed', 'result_sha':'a'*40, 'engineer':'eng',
            'engineering':{'status':'passed','sha':'a'*40,'evidence':['unit test exit 0']},
            'qa':{'verdict':'passed','sha':'a'*40,'reviewer':'qa', 'evidence':['review record']},
            'owner_approval':False, 'release_approval':False, 'release_evidence':[]}


class QualityGateTests(unittest.TestCase):
    def test_qa_pass_can_be_consistent_without_owner_acceptance(self):
        self.assertEqual(check(completed()), [])

    def test_engineering_success_without_test_and_wrong_revision_fail(self):
        r = completed(); r['engineering']['status']='not_run'
        self.assertTrue(check(r))
        r = completed(); r['engineering']['sha']='b'*40
        self.assertTrue(check(r))

    def test_partial_or_wrong_revision_cannot_be_qa_passed(self):
        r = completed(); r['qa']['verdict']='partial'; self.assertTrue(check(r))
        r['state']='qa_partial'; self.assertEqual(check(r), [])
        r['qa']['sha']='b'*40; self.assertTrue(check(r))

    def test_self_review_and_unverified_release_blocked(self):
        r=completed(); r['qa']['reviewer']='eng'; self.assertTrue(check(r))
        r=completed(); r['state']='owner_accepted'; self.assertTrue(check(r))
        r['owner_approval']=True; self.assertEqual(check(r), [])
        r['state']='released'; self.assertTrue(check(r))
        r['release_approval']=True; r['release_evidence']=['release id']; self.assertEqual(check(r), [])

    def test_malformed_is_never_accepted(self):
        for field, value in [('state', []), ('engineering', None), ('qa', []), ('owner_approval',1),
                             ('release_evidence','x'), ('result_sha','main')]:
            with self.subTest(field=field):
                r=copy.deepcopy(completed()); r[field]=value; self.assertTrue(check(r))
