# Temporal evidence contract

The shared Python API lives in `backend.contracts`. Ingestion wraps each original
record in an Event. The source time drives history. The ingestion time records
when the worker saw it. Both require offsets and normalize to UTC.

```json
{"evidence":{"source":"slack","id":"S1","time":"2023-01-10T09:00:00Z","actor":"Dev A","text":"I propose moving Atlas from AWS to GCP to simplify analytics."},"ingested_at":"2026-12-16T12:00:00Z"}
```

Extraction supplies stable entity IDs and observation intervals. For example,
p1 represents Dev A and t1 represents GCP. Both intervals must cover this edge.

```json
{"subject":"p1","predicate":"ADVOCATED_FOR","object":"t1","occurred_at":"2023-01-10T09:00:00Z","citation":{"source":"slack","id":"S1"},"status":"observed"}
```

Before writing to Neo4j, validate the batch with `Investigation.model_validate(payload)`.
Deduplicate identical replays by (source, id) upstream and flag conflicting copies.
A duplicate inside a batch fails validation. Graph reads should use read-only,
parameterized queries. Build a fresh Investigation from only the retrieved events,
entities, relationships and answer segments. Call `timeline()` for deterministic
ordering by time, source and ID.

The planned WebSocket API will send one validated Segment per frame via
`segment.model_dump_json()`. Example frame for the UI

```json
{"text":"Dev A proposed GCP.","status":"observed","citations":[{"source":"slack","id":"S1"}]}
```

Use inferred for interpretations. A citation proves the record exists in the
retrieved set. Whether the text supports the claim requires a separate check.
With no evidence, return no segments and show an insufficient-evidence state.

Expected Atlas sequence: S1 proposes GCP, J1 flags downtime, G1 implements migration. J1 does not imply opposition to GCP. G1 does not prove cost savings. A query ending in February must exclude G1.

Return answer segments with evidence IDs, nodes, edges and timeline events. Resolve every ID against the retrieved events before display. If no supporting event exists, report the gap. Preserve evidence IDs through cluster summaries. Scope follow-ups by session and date range.
