import tempfile
import unittest
from pathlib import Path
from healthcare_claims_etl.source_adapter import parse_source_record

class TestSourceAdapter (unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(parse_source_record({'claim_id': 'K1'})['claim_id'], 'K1')
        with self.assertRaises(ValueError): parse_source_record({'claim_id': ''})

if __name__ == "__main__":
    unittest.main()
