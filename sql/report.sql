USE service_health;

SELECT
    id,
    opened_at,
    recovered_at,
    CASE
        WHEN recovered_at IS NULL THEN 'OPEN'
        ELSE 'RECOVERED'
    END AS incident_status,
    TIMESTAMPDIFF(SECOND, opened_at, recovered_at) AS outage_seconds
FROM incidents
ORDER BY id DESC;
