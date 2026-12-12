"""Domain rules for healthcare-claims-etl: synthetic healthcare claims ingestion."""
PROJECT_PROFILE = {"name": "healthcare-claims-etl", "domain": "synthetic healthcare claims ingestion", "entity": "claim"}

def calculate_domain_metric(records):
    """Return a transparent count and non-empty-record ratio for the domain input."""
    total = len(records)
    populated = sum(any(value not in (None, "") for value in row.values()) for row in records)
    return {"entity": PROJECT_PROFILE["entity"], "records": total,
            "populated_pct": round(100 * populated / total, 2) if total else None}
