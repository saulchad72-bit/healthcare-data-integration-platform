"""Target adapter for healthcare-claims-etl; emits a stable target record shape."""
from datetime import datetime, timezone

def build_target_record(record, batch_id="local-demo"):
    return {"business_key": str(record.get("claim_id", "")),
            "business_value": record.get("member_id"),
            "batch_id": batch_id,
            "processed_at": datetime.now(timezone.utc).isoformat()}
