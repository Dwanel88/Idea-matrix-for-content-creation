# Engine Pipeline Contracts

## Canonical hand-offs

### Engine 1 → Engine 2

Engine 1 report fields:
- `project_id`
- `shots[]`: stable `shot_id`, time range/timecode when known, purpose, findings, evidence, confidence
- `sequences[]`: stable `sequence_id`, member shot IDs, diagnosis, evidence
- `inputs_inspected[]`, `limitations[]`

Engine 2 must preserve the original shot and sequence IDs when targeting matches. It must not invent reference timestamps or claims.

### Engine 2 → Engine 3

Engine 2 report fields:
- `project_id`
- `references[]`: source, access/licensing state, observations, limitations
- `matches[]`: `match_id`, `reference_id`, target shot/sequence IDs, rationale, borrow/avoid guidance, evidence and confidence
- `creative_direction`, `inputs_inspected[]`, `limitations[]`

A missing provider means no discovery/analysis from that provider; it does not invalidate supplied reference metadata.

### Engine 3 output

Engine 3 emits the existing Edit Blueprint contract. Decisions remain proposed until editor approval. Timeline provenance must identify whether the state was live, saved-only, partial, unavailable or not supplied.

## Compatibility

- Schema versions use semantic versioning.
- Additive optional fields are preferred for minor revisions.
- Breaking renames/removals require a major schema version and migration.
- Adapters may normalize legacy field names, but must retain raw schema/version metadata and surface warnings.
- Do not infer chronology from shot IDs or silently coerce project identity.
