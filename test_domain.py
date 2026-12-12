import tempfile
import unittest
from pathlib import Path
from healthcare_claims_etl.domain import PROJECT_PROFILE, calculate_domain_metric

class TestDomain (unittest.TestCase):
    def test_behavior(self):
        result = calculate_domain_metric([{'id': 1}, {}])
        self.assertEqual(result['records'], 2)
        self.assertEqual(PROJECT_PROFILE['name'], 'healthcare-claims-etl')

if __name__ == "__main__":
    unittest.main()
