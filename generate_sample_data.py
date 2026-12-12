import csv
from pathlib import Path

path = Path("data/generated-records.csv")
path.parent.mkdir(exist_ok=True)
with path.open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=["claim_id", "member_id", "batch_id"])
    writer.writeheader()
    for index in range(1, 101):
        writer.writerow({"claim_id": f"GEN{index:04d}", "member_id": f"sample-{index}", "batch_id": "generated-001"})
print(f"Wrote {path}")
