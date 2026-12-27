# IDEA MATRIX — Modular Creative Direction & Video Production System

IDEA MATRIX is a modular, evidence-led system for video analysis, creative direction, reference research, edit planning and DaVinci Resolve-assisted post-production.

## Specialist engines
1. **Engine 1 — Shot-by-Shot Analysis:** inspect footage and diagnose shot/sequence strengths, issues and opportunities.
2. **Engine 2 — Reference Matching:** analyse user-provided references first, then discover additional references when useful.
3. **Engine 3 — Edit Decision Engine:** combine footage intelligence, reference analysis and the brief into an evidence-backed editing blueprint.

Engine 3 documentation: [Specification](./docs/ENGINE_3_SPECIFICATION.md) · [Implementation status](./docs/ENGINE_3_IMPLEMENTATION_STATUS.md) · [Engine package](./engine/edit_decision/README.md)

## Core editing principle
The [Live Timeline Authority Principle](./docs/LIVE_TIMELINE_AUTHORITY.md) makes the current DaVinci Resolve timeline the source of truth. Manual editor changes take precedence over cached analysis, previous decisions and generated blueprints.

## Development status
Engine 3 planning modules 0.2.0 are committed: report normalization, provisional story-beat mapping, descriptive pacing diagnostics, creative-direction aggregation, feasibility checks, final-audit checklist, render provenance comparison and a fail-closed Resolve gateway. Automated tests and a Python 3.11–3.13 GitHub Actions workflow are present. An initial CI run exposed a backwards-compatibility failure; the reference-informed output alias has been restored, and the corrected commit is awaiting a fresh workflow result.

**Not yet operational:** concrete Resolve scripting/live timeline reader, timeline fingerprint generation, approved timeline writes, render queue monitoring, media-based visual/audio/colour analysis, and verified final-export comparison. Engine 1 source package also needs recovery and integration verification.
