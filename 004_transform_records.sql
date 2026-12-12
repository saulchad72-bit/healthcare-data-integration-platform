-- healthcare-claims-etl: synthetic healthcare claims ingestion
SELECT record_id, business_key, event_time, TRIM(payload) AS payload_clean, batch_id
FROM source_records
WHERE business_key IS NOT NULL AND TRIM(business_key) <> '';
