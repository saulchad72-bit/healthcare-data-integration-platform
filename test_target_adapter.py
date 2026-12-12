import tempfile
import unittest
from pathlib import Path
from healthcare_claims_etl.target_adapter import build_target_record

class TestTargetAdapter (unittest.TestCase):
    def test_behavior(self):
        result = build_target_record({'claim_id': 'K1', 'member_id': 'V'}, 'batch-1')
        self.assertEqual(result['business_key'], 'K1')
        self.assertEqual(result['batch_id'], 'batch-1')

if __name__ == "__main__":
    unittest.main()
