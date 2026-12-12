from pathlib import Path
from healthcare_claims_etl.io import read_csv
from healthcare_claims_etl.validation import validate_required

rows = read_csv(Path("data/records.csv"))
results = [validate_required(row, ["claim_id"]) for row in rows]
print({"rows": len(rows), "valid": sum(item["valid"] for item in results)})
