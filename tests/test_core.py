import unittest
from local_delivery_attempt_reconcile import run
fixture = {'attempts': ['a', 'a', 'b'], 'acknowledgements': ['a', 'z']}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'unconfirmed': ['b'], 'unexpected': ['z'], 'repeat_attempts': [{'id': 'a', 'count': 2}], 'repeated_acknowledgements': []})
    def test_boundary(self):
        self.assertEqual(run({'attempts': [], 'acknowledgements': []}), {'unconfirmed': [], 'unexpected': [], 'repeat_attempts': [], 'repeated_acknowledgements': []})
