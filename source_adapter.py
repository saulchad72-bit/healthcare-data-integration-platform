"""Source adapter for healthcare-claims-etl; keeps source-specific parsing separate from transforms."""
from .transforms import normalize_record

def parse_source_record(record):
    normalized = normalize_record(record)
    if "claim_id" in normalized and normalized["claim_id"] in (None, ""):
        raise ValueError("source key is required: claim_id")
    return normalized
