# Engine 3 — Edit Decision Engine (foundation 0.1.0)

Engine 3 turns Engine 1 shot/sequence analysis and Engine 2 reference matches into a structured, reviewable editing blueprint. It is advisory by default and never directly changes a Resolve timeline in this foundation.

## Defaults
- Creative authority: hybrid. Decisions are proposed with rationale and evidence; editor approval/override is required.
- Resolve integration: assisted. The blueprint is the execution contract; actual Resolve writes require a live adapter, explicit approval, and timeline freshness checks.
- References are inspiration and evidence, not commands. Engine 2 matches do not automatically create edit operations.
- Missing inputs produce explicit limitations, not fabricated content.

## Actions
KEEP, TRIM, EXTEND, MOVE, REMOVE, REPLACE, REORDER, ENHANCE, REVIEW.

## Use
Import DecisionInput and EditDecisionPipeline from engine.edit_decision. Pass the Engine 1 report, Engine 2 report, brief and any known timeline provenance. Call to_dict() on the returned blueprint for JSON-compatible output.

## Live timeline safety
TimelineAuthorityGuard fails closed unless the adapter reports state_scope=live and a current fingerprint matching the approved snapshot. Any mismatch requires reinspection and renewed approval. Saved-only, partial, unavailable, or missing state cannot authorize timeline writes or IDEA MATRIX-initiated renders. Manual Resolve rendering remains independent.

## Current scope and limitations
This is a tested foundation, not a completed autonomous editor. It does not yet implement sequence optimization, pacing models, Resolve scripting, actual timeline fingerprint extraction, marker writing, render queue control, render monitoring, or final-video comparison. ResolveAdapter is an interface boundary only. Resolve edition/version/runtime capabilities must be detected by a future adapter.
