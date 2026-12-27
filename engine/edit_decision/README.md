# Engine 3 — Edit Decision Engine (0.2.0 planning modules)

Engine 3 converts Engine 1 footage analysis, Engine 2 reference matches, the brief and declared constraints into a reviewable edit blueprint. It is advisory by default.

## Defaults
- Creative authority: hybrid. The engine proposes and explains; the editor approves, rejects or overrides.
- Resolve integration: assisted. The gateway requires explicit approval and a fresh live timeline fingerprint before delegating an operation.
- References inform creative direction but never command edits.
- Missing or incompatible inputs produce limitations and warnings, not invented footage or decisions.

## Modules
- contracts.py: normalize Engine 1/2 report shapes and check project identity.
- story_architecture.py: provisional beat mapping from supplied shot-purpose metadata.
- pacing.py: descriptive duration analysis; no universal cut rate or automatic trimming.
- creative_direction.py: brief, reference and constraint synthesis.
- feasibility.py: declared prerequisite and execution-state checks.
- final_audit.py: evidence-driven final export checklist.
- render_verification.py: compare supplied render provenance with a live timeline snapshot.
- timeline_authority.py and resolve_adapter.py: fail-closed timeline safety and adapter boundary.

## Use
Import DecisionInput and EditDecisionPipeline from engine.edit_decision. Pass the Engine 1 report, Engine 2 report, brief and any known timeline provenance. Call to_dict() on the returned blueprint.

## Live timeline safety
SafeResolveGateway inspects the live timeline immediately before a proposed operation. It requires explicit approval and a matching fingerprint. Any mismatch or unavailable live state blocks the operation. Native manual rendering inside Resolve remains independent of IDEA MATRIX.

## Important limitations
This is a planning foundation, not a working automated editor. No concrete Resolve scripting bridge, live fingerprint generator, clip reader, marker writer, render queue integration or media decoder is included. Render verification compares supplied provenance only and cannot prove visual equivalence. Engine 1's archived package still needs recovery and contract-level integration testing. Run the unit suite in a configured Python environment; source tests have not yet been confirmed passing.
