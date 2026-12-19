import unittest
from datetime import datetime, timedelta, timezone
from tools.capabilities import Capability, CapabilityRegistry

NOW = datetime(2026, 12, 18, 12, tzinfo=timezone.utc)
class CapabilityTests(unittest.TestCase):
    def test_confirmed_evidence_is_time_limited(self):
        registry = CapabilityRegistry([Capability('parallel', 'confirmed', NOW, 'test run')])
        self.assertEqual(registry.status('parallel', NOW, timedelta(hours=1)), 'confirmed')
        self.assertEqual(registry.status('parallel', NOW + timedelta(hours=2), timedelta(hours=1)), 'unknown')

    def test_unknown_and_unverified_do_not_become_confirmed(self):
        registry = CapabilityRegistry([Capability('drive', 'available-but-untested', NOW, '')])
        self.assertEqual(registry.status('missing', NOW, timedelta(hours=1)), 'unknown')
        self.assertEqual(registry.status('drive', NOW, timedelta(hours=1)), 'available-but-untested')

    def test_confirmed_needs_evidence_and_timezone(self):
        with self.assertRaises(ValueError): Capability('x', 'confirmed', NOW, '')
        with self.assertRaises(ValueError): Capability('x', 'confirmed', NOW.replace(tzinfo=None), 'evidence')

    def test_duplicate_and_future_claims_are_not_trusted(self):
        item = Capability('x', 'confirmed', NOW, 'evidence')
        with self.assertRaises(ValueError): CapabilityRegistry([item, item])
        reg = CapabilityRegistry([item])
        self.assertEqual(reg.status('x', NOW - timedelta(seconds=1), timedelta(hours=1)), 'unknown')

    def test_negative_ttl_is_rejected(self):
        with self.assertRaises(ValueError): CapabilityRegistry([]).status('x', NOW, timedelta(seconds=-1))
