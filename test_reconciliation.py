import tempfile
import unittest
from pathlib import Path
from healthcare_claims_etl.reconciliation import compare_key_sets

class TestReconciliation (unittest.TestCase):
    def test_behavior(self):
        result = compare_key_sets(['a', 'b'], ['a'])
        self.assertFalse(result['reconciled'])
        self.assertEqual(result['missing_in_target'], ['b'])

if __name__ == "__main__":
    unittest.main()
