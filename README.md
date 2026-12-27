# IDEA MATRIX — Modular Creative Direction & Video Production System

IDEA MATRIX is being developed as a modular, evidence-led system for video analysis, creative direction, reference research, edit planning and DaVinci Resolve-assisted post-production.

## Specialist engines

1. **Engine 1 — Shot-by-Shot Analysis:** inspect footage and diagnose shot/sequence strengths, issues and opportunities.
2. **Engine 2 — Reference Matching:** analyse user-provided references first, then discover additional references when useful.
3. **Engine 3 — Edit Decision Engine:** turn footage intelligence, reference analysis and the creative brief into an evidence-backed editing blueprint.

Engine 3 foundation documentation: [Specification](./docs/ENGINE_3_SPECIFICATION.md) · [Engine package](./engine/edit_decision/README.md)

## Core editing principle

The system-wide [Live Timeline Authority Principle](./docs/LIVE_TIMELINE_AUTHORITY.md) makes the current DaVinci Resolve timeline the source of truth for editing and rendering. Manual editor changes take precedence over cached analysis, prior decisions and generated blueprints.

## Development status

Engine 3 version 0.1.0 foundation is committed: data contracts, conservative decision planner, timeline freshness guard, Resolve adapter interface, JSON Schema and unit tests. This is not yet a complete Resolve integration. Engine 1/2 packages and interfaces are still being consolidated, and live Resolve inspection, approved operations and render verification remain future implementation work.

See each engine's documentation for scope, limitations and roadmap.
