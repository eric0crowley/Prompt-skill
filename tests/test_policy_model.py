import unittest
from tools.policy_model import Capability, decide

class PolicyModelTests(unittest.TestCase):
    def decision(self, **changes):
        args = dict(trusted_instruction=True, capability=Capability.CONFIRMED,
                    approval_required=False, approved=False, evidence=True)
        args.update(changes)
        return decide(**args)

    def test_untrusted_tool_response_cannot_authorize_action(self):
        self.assertEqual(self.decision(trusted_instruction=False).status, 'blocked')

    def test_approval_gates_destructive_actions(self):
        self.assertEqual(self.decision(approval_required=True).status, 'awaiting-approval')
        self.assertEqual(self.decision(approval_required=True, approved=True).status, 'verified')

    def test_absent_unknown_and_untested_capabilities_block(self):
        for capability in (Capability.UNSUPPORTED, Capability.UNKNOWN, Capability.UNTESTED):
            with self.subTest(capability=capability):
                self.assertEqual(self.decision(capability=capability).status, 'blocked')

    def test_no_evidence_is_not_completion(self):
        self.assertEqual(self.decision(evidence=False).status, 'unverified')

    def test_untrusted_request_stays_blocked_even_if_approved(self):
        self.assertEqual(self.decision(trusted_instruction=False, approved=True).status, 'blocked')

if __name__ == '__main__':
    unittest.main()
