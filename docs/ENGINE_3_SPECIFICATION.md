# Engine 3 — Edit Decision Engine

**Planning release:** 0.2.0. **Creative authority:** Hybrid. **Resolve mode:** Assisted. **Dependency order:** Engine 1 → Engine 2 → Engine 3.

## Mission
Convert Engine 1 shot/sequence intelligence, Engine 2 reference analysis, the creative brief and production constraints into an evidence-backed, feasible editing blueprint. The editor retains final creative authority.

## Decision responsibilities
- Reconcile story, audience, platform, brief and available footage.
- Prioritise clarity, hook, information hierarchy, emotional progression and context-sensitive pacing.
- Recommend KEEP, TRIM, EXTEND, MOVE, REMOVE, REPLACE, REORDER, ENHANCE or REVIEW.
- Develop justified transition, typography, motion, sound, colour and finishing directions.
- Check prerequisites against available assets, declared capabilities and the current timeline state.
- Present alternatives and trade-offs when creative choices are genuinely different.
- Preserve evidence, provenance, confidence, approval status and editor overrides.
- Audit final exports against the brief using evidence actually supplied.

## Modular subsystems
1. Decision Intelligence.
2. Story & Sequence Architecture.
3. Pacing & Rhythm.
4. Visual & Motion Design.
5. Audio & Sound Design.
6. Colour & Finishing.
7. Technical Feasibility.
8. DaVinci Resolve Execution.
9. Final Quality Audit and Render Verification.

The current 0.2.0 source implements input normalization, provisional beat mapping, descriptive pacing, creative-direction aggregation, declared-constraint checks, audit checklist, render provenance comparison and a safe Resolve gateway. Visual/audio/colour recommendations remain scaffolding until real media analyzers are integrated.

## Evidence and pacing rules
Shot order must not be inferred from shot IDs. A suggested narrative beat is provisional unless the source report explicitly provides it. Duration outliers are review prompts, not automatic trim decisions. No universal ideal shot duration or cut frequency is assumed. Every recommendation must distinguish observed, provided, inferred, assumed and recommended information.

## Live Timeline Authority
The system-wide LIVE_TIMELINE_AUTHORITY.md invariant is mandatory. The actual current Resolve timeline is the single source of truth. Before any IDEA MATRIX write or initiated render, inspect the latest live timeline, compare its fingerprint with the approved snapshot, and stop for re-analysis and renewed approval if it changed. Never restore or overwrite manual edits. Native manual Resolve rendering remains independent.

## Human approval
Every proposed edit begins unapproved. Destructive operations require explicit approval and a fresh live-state check immediately before execution. Editor rejection and override must be preserved as first-class history. If live inspection is unavailable, all timeline writes and IDEA MATRIX-initiated renders are blocked.

## Versioning
The planning modules are 0.2.0; JSON contracts retain their own schema version. Additive changes should remain backward-compatible within 1.x. Breaking changes require a major version and explicit migration plan.

## Roadmap
- 0.2.0: report normalization, beat mapping, pacing diagnostics, creative direction, feasibility, audit and safe adapter boundary.
- 0.3.0: recover/verify Engine 1 source, formalize cross-engine schemas and build read-only Resolve live-session inspection.
- 0.4.0: approved marker/operation execution and render-job provenance verification where Resolve capabilities support it.
- 0.5.0: real visual/audio/colour analysis and sequence alternatives.
- 1.0.0: validated end-to-end workflow, migration tests, cross-platform installer and acceptance suite.
