import tempfile
import unittest
from pathlib import Path
from healthcare_claims_etl.contracts import validate_contract
from healthcare_claims_etl.exceptions import DataContractError

class TestContracts (unittest.TestCase):
    def test_behavior(self):
        self.assertTrue(validate_contract({'id': '1', 'state': 'ok'}, {'required': ['id'], 'enum': {'state': ['ok']}}))
        with self.assertRaises(DataContractError): validate_contract({}, {'required': ['id']})

if __name__ == "__main__":
    unittest.main()
