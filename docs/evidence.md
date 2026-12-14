# Proposed evidence contract

Use (source, id) as the replay key. Parse event time as UTC, separate from ingestion time. Keep first_seen and last_seen on every entity and occurred_at plus source and id on every relationship. Reject missing timestamps. Break ties by source and ID.

Expected Atlas sequence: S1 proposes GCP, J1 flags downtime, G1 implements migration. J1 does not imply opposition to GCP. G1 does not prove cost savings. A query ending in February must exclude G1.

Return answer segments with evidence IDs, nodes, edges and timeline events. Resolve every ID against the retrieved events before display. If no supporting event exists, report the gap. Preserve evidence IDs through cluster summaries. Scope follow-ups by session and date range.
