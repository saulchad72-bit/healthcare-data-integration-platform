import tempfile
import unittest
from pathlib import Path
from healthcare_claims_etl.adapters import map_record, coerce_types

class TestAdapters (unittest.TestCase):
    def test_behavior(self):
        self.assertEqual(map_record({'src': '4'}, {'src': 'dest'}), {'dest': '4'})
        self.assertEqual(coerce_types({'n': '4'}, {'n': 'int'})['n'], 4)

if __name__ == "__main__":
    unittest.main()
