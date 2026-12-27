# Engine 3 — Edit Decision Engine

Version: 0.1.0 foundation. Authority model: Hybrid (AI proposes; editor decides). Resolve mode: Assisted execution. Dependency order: Engine 1 → Engine 2 → Engine 3.

## Mission
Convert evidence from Shot-by-Shot Analysis (Engine 1), Reference Matching (Engine 2), the creative brief, and production constraints into a coherent, feasible, shot-by-shot and sequence-level edit blueprint.

## Decision responsibilities
1. Reconcile story, audience, platform, brief and available footage.
2. Prioritise narrative clarity, hook, information hierarchy, emotional progression and pacing.
3. Decide among KEEP, TRIM, EXTEND, MOVE, REMOVE, REPLACE, REORDER, ENHANCE and REVIEW.
4. Plan transitions, typography, motion graphics, sound, colour and finishing only where justified by the material and brief.
5. Check feasibility against actual footage, time, software version/edition, hardware and available tools.
6. Produce alternatives where creative trade-offs are meaningful.
7. Generate a structured production blueprint for editor review and later execution.
8. Audit the final export against the approved brief and current render evidence when supplied.

## Required decision record
Every decision identifies target, action, rationale, expected benefit, trade-offs, implementation notes, supporting evidence, priority, confidence and approval status. Recommendations without evidence are labelled as assumptions or low-confidence proposals.

## Sequence architecture
The mature engine should support narrative beats such as hook, context, development, proof/demo, payoff and CTA, but must not force this structure onto every format. Sequence order is selected from the brief and available material. Pacing is relative to information density, dialogue, emotional intensity, visual change, music/sound, comprehension and platform context; there is no universal ideal cut rate.

## Specialist subsystems
- Decision Intelligence: synthesize Engine 1/2 findings and brief.
- Story & Sequence Architecture: narrative order, beats, continuity and payoff.
- Pacing & Rhythm: shot duration and information/emotional rhythm.
- Visual & Motion Design: typography, compositing, transitions, camera movement and graphics.
- Audio & Sound Design: dialogue intelligibility, ambience, music, transitions and sound effects.
- Colour & Finishing: shot consistency and reference-informed grade direction.
- Technical Feasibility: footage availability, codecs, resolution, frame rate, tools, Resolve capabilities and compute constraints.
- Resolve Execution: approved markers/operations through a capability-detected local adapter.
- Final Quality Audit: story, continuity, audio, visual, technical and export checks.

## Live Timeline Authority
The system-wide invariant in LIVE_TIMELINE_AUTHORITY.md is mandatory. Engine 3 must inspect the latest live Resolve timeline before any operation, detect divergence from the approved snapshot, preserve manual edits, and stop on stale or unverifiable state. Blueprints are advisory. Native manual Resolve rendering is independent of IDEA MATRIX. No operation may restore an earlier timeline or silently overwrite editor changes.

## Human approval and execution
All proposed changes begin as proposed and require editor approval. Editor rejection, manual override and revision history are first-class outcomes. Destructive operations require fresh live-state inspection and explicit approval immediately before execution. A changed timeline invalidates the affected approval until reconciled. The foundation exposes an adapter interface but does not claim working Resolve connectivity.

## Versioning and compatibility
JSON schema is versioned. Future additions should be backward-compatible within 1.x; breaking contracts require 2.0. Preserve project history and editor overrides through migrations.

## Roadmap
- 0.1.0: contracts, conservative planner, timeline guard, schema and tests.
- 0.2.0: sequence graph, beat mapping, pacing and alternative cuts.
- 0.3.0: Resolve live-session adapter, fingerprint coverage and read-only timeline inspection.
- 0.4.0: approved marker/operation execution and render-job verification where supported.
- 1.0.0: validated end-to-end workflow, migrations, cross-platform installer and acceptance suite.
