# Live Timeline Authority Principle

**Status:** Core architectural invariant  
**Applies to:** IDEA MATRIX core, all specialist engines, DaVinci Resolve adapters, execution planning, render orchestration, and output verification.

## 1. Governing rule

The current in-memory timeline in DaVinci Resolve is the single source of truth for the edit that will be rendered.

The editor's latest manual changes take precedence over:
- Cached timeline snapshots or analysis results.
- Earlier IDEA MATRIX recommendations or edit decisions.
- Generated production blueprints and edit decision lists.
- Previously generated timelines, render plans, or automation instructions.

A blueprint describes intent. It is not a replacement for the live Resolve timeline.

## 2. Preserve editor authority

IDEA MATRIX must treat manual changes as intentional unless the editor says otherwise. This includes clip additions, removals, moves and trims; track changes; transitions; titles and graphics; keyframes; effects; colour adjustments; audio edits; speed changes; and sequence restructuring.

IDEA MATRIX must not silently:
- Restore an earlier timeline state.
- Reapply an old edit plan over newer manual work.
- overwrite, delete, move, or alter editor changes.
- Assume that its last known snapshot is still current.

Any proposed operation that could conflict with changes made after the relevant snapshot must be paused for reinspection and, where ambiguity remains, editor approval.

## 3. Read-before-write and freshness checks

Before an IDEA MATRIX-initiated timeline operation:
1. Identify the Resolve project and exact target timeline.
2. Read the latest timeline state available through the installed Resolve integration.
3. Compare it with the last inspected state and record detected changes.
4. Reconcile the proposed operation against the current state.
5. Refuse to apply stale or ambiguous instructions.
6. Preserve a record of the state and approval used for the operation.

Use stable project/timeline identifiers where available. A timeline fingerprint may combine ordered track/clip identities, source references, timeline positions, durations, track assignments, and relevant properties. The fingerprint is a change-detection aid, not proof that every Resolve property has been captured. Record the coverage and limitations of the adapter.

Never claim that a timeline is unchanged when the integration cannot inspect all relevant state.

## 4. Render authority

There are two distinct workflows:

### Native manual Resolve render
When the editor renders directly in Resolve, Resolve's current in-memory target timeline is authoritative. This workflow must remain usable without Claude Code or IDEA MATRIX running. IDEA MATRIX must not intercept, redirect, or substitute a previously generated render plan for the native Resolve render.

IDEA MATRIX cannot claim to have verified a manually initiated render unless it has actually received reliable evidence of the render target, job completion, and output.

### IDEA MATRIX-initiated render
Before submitting a render job:
1. Resolve the intended project and timeline explicitly.
2. Re-read the latest available live timeline state immediately before submission.
3. Check for changes since the last analysis, edit operation, or render plan.
4. Use Resolve's native render pipeline against that timeline; do not reconstruct the edit from cached analysis, a blueprint, or a stale export list.
5. Confirm render settings and destination with the editor or the approved job configuration.
6. Record the render job identifier/status and the timeline-state fingerprint or best available snapshot reference.
7. Verify completion and inspect the resulting file metadata where supported.

If the intended timeline cannot be identified, the latest state cannot be read, or the adapter cannot establish that the render targets the current timeline, stop and explain the limitation. Do not silently fall back to an older snapshot or output.

## 5. Unsaved changes and API limitations

The in-memory Resolve timeline may contain edits that have not been saved. A connector that can only inspect saved project data is not sufficient to establish the current live state.

Adapters must declare whether they inspect:
- The live in-memory Resolve session.
- Saved project state only.
- A previously exported or cached representation.

If live state is unavailable, label the state as incomplete or stale. Do not present a saved-state comparison as proof that unsaved manual edits are included. Native manual rendering remains available directly in Resolve regardless of IDEA MATRIX's ability to inspect it.

Resolve scripting/API capabilities vary by Resolve version, edition, platform, configuration, and runtime. Detect capabilities at runtime; do not assume that every installation supports external scripting, render-queue control, complete timeline inspection, or render monitoring.

## 6. Render identity and stale-output protection

A render record should include, when available:
- Project and timeline identifiers/names.
- Resolve version and detected integration capabilities.
- Timeline state fingerprint and inspection timestamp.
- Whether the state was live, saved-only, partial, or unavailable.
- Render settings, destination, job identifier, start/end status.
- Output path, file size, duration, frame size, frame rate, and modification time.
- Any verification gaps or warnings.

Do not identify an output as the latest render merely because a file exists at the expected path. Distinguish a newly completed render from an older file with the same name. Where reliable evidence is unavailable, report verification as unknown.

## 7. Conflict policy

When a manual change conflicts with an earlier IDEA MATRIX decision:
- The manual change wins.
- Mark the earlier decision as superseded or requiring review.
- Reanalyse the affected region if requested or necessary.
- Do not automatically revert the manual change.

When a user asks IDEA MATRIX to make a new edit, apply only the approved operation against the latest inspected timeline state. If the target has changed since approval, request renewed approval.

## 8. Required system-wide integration

- **Core orchestrator:** enforces this invariant and passes timeline-state provenance between modules.
- **Engine 1 — Shot-by-Shot Analysis:** reports the inspected timeline/version and does not assume its analysis remains current after edits.
- **Engine 2 — Reference Matching:** supplies recommendations only; it never overrides timeline state.
- **Engine 3 — Edit Decision Engine:** reconciles decisions with the latest live timeline and preserves manual overrides.
- **Production Blueprint:** is advisory and must be regenerated or marked stale when the timeline diverges.
- **Resolve adapter:** reports live/saved/partial inspection capability and performs safe, approved operations.
- **Render orchestration:** targets the current Resolve timeline through Resolve's native render pipeline.
- **Final Video Audit:** compares the exported file with the intended current timeline/render record where evidence permits; it must disclose unverifiable properties.

## 9. Acceptance tests

1. Manually move a clip after IDEA MATRIX analysis; a later IDEA MATRIX operation detects the change and does not restore the old position.
2. Manually change a title, transition, grade, or audio edit; a subsequent native Resolve render includes the current edit.
3. Manually add or remove footage; stale edit instructions are not applied blindly.
4. An IDEA MATRIX-initiated render re-reads the intended timeline immediately before submission.
5. If only saved project state is inspectable while unsaved changes exist, the system reports that live-state verification is unavailable.
6. A render request with an ambiguous project/timeline target is blocked rather than guessed.
7. A previous output file is not misreported as a newly completed render.
8. If the Resolve integration is unavailable, the editor can still render manually in Resolve without IDEA MATRIX.
9. A stale blueprint is flagged and cannot silently overwrite newer timeline work.
10. Every operation and render record identifies the state evidence and verification limitations.

## 10. Non-negotiable statement

**IDEA MATRIX adapts to the editor's current timeline. The editor does not have to adapt the timeline to IDEA MATRIX. DaVinci Resolve's current timeline—not an AI-generated plan—is the authority for the final render.**
