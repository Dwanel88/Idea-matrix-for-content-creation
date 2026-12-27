# IDEA MATRIX — Modular Creative Direction & Video Production System

IDEA MATRIX is a modular, evidence-led system for video analysis, creative direction, reference research, edit planning and DaVinci Resolve-assisted post-production.

## Specialist engines
1. **Engine 1 — Shot-by-Shot Analysis:** inspect footage and diagnose shot/sequence strengths, issues and opportunities.
2. **Engine 2 — Reference Matching:** analyse user-provided references first, then discover additional references when useful.
3. **Engine 3 — Edit Decision Engine:** combine footage intelligence, reference analysis and the brief into an evidence-backed editing blueprint.

## Integration
The three-engine coordinator is available at `engine/pipeline.py`. It accepts an Engine 1 report, runs the Engine 2 reference-ingestion pipeline, and passes both reports into Engine 3 to produce an advisory edit blueprint.

This is an **integration foundation**, not yet a fully automated pipeline:
- Engine 1's archived package is only a scaffold; media decoding, shot detection, frame/audio extraction and analysis are not implemented in the archive.
- Engine 2 has contracts and provider interfaces, but no bundled concrete discovery or vision-analysis provider and no completed shot-to-reference matching stage.
- Engine 3 creates an advisory blueprint; it is not an automated editor and has no concrete Resolve scripting bridge.

See [Engine Integration Plan](./docs/ENGINE_INTEGRATION_PLAN.md), [Pipeline Contracts](./schemas/engine-pipeline-contracts.md), and the [shared report envelope](./schemas/engine-report-envelope.schema.json).

Engine 3 documentation: [Specification](./docs/ENGINE_3_SPECIFICATION.md) · [Implementation status](./docs/ENGINE_3_IMPLEMENTATION_STATUS.md) · [Engine package](./engine/edit_decision/README.md)

## Core editing principle
The [Live Timeline Authority Principle](./docs/LIVE_TIMELINE_AUTHORITY.md) makes the current DaVinci Resolve timeline the source of truth. Manual editor changes take precedence over cached analysis, previous decisions and generated blueprints. If live state cannot be inspected, IDEA MATRIX must not write to the timeline or initiate a render. Native manual Resolve rendering remains independent.

## Development status
Engine 3 planning modules 0.2.0 and the initial three-engine coordinator are committed on the integration branch. Existing Engine 3 CI passed for the tested source commit `7d287c2883dbc1567a31875b8029ff7d1dc02266`; the new integration tests still require a fresh CI run.

**Not yet operational:** Engine 1 media analysis, Engine 2 concrete discovery/analysis providers and shot-specific matching, Resolve live timeline reader/fingerprinting, approved timeline writes, render queue monitoring, automated visual/audio/colour analysis, and verified final-export comparison.
