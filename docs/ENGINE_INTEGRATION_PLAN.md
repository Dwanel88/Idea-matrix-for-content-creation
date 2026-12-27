# IDEA MATRIX — Three-Engine Integration Foundation

**Status:** consolidation workstream; not a claim of end-to-end operational readiness.

## Pipeline contract

`Engine 1 → Engine 2 → Engine 3`

1. Engine 1 supplies evidence-backed shot and sequence analysis.
2. Engine 2 receives the Engine 1 report as context, analyses user-provided references first, optionally discovers more, and emits reference records and shot/sequence matches.
3. Engine 3 consumes both reports plus the brief, constraints and editor overrides, then emits an advisory edit blueprint.

The engines remain independently callable. Shared contracts are versioned and provider-neutral.

## Repository audit at integration start

- Engine 1 was present only as `releases/engine-1-shot-analysis.zip`. Its archive contains a small scaffold: documentation, config, models, orchestrator, a Resolve capability probe, a schema and one contract test. It does **not** contain the planned media decoding, shot detection, frame extraction, audio extraction or intelligence implementations. It must not be described as a functioning shot-analysis engine.
- Engine 2 source is present under `engine/reference_matching/`. It has data models, provider protocols, configuration, a scoring helper and a reference-ingestion pipeline. Discovery and analysis require registered providers; no concrete provider is bundled. The current pipeline does not yet produce shot-specific matches from Engine 1 findings.
- Engine 3 source is present under `engine/edit_decision/`. It produces an advisory planning blueprint from normalized report inputs. It is not an automated editor and has no concrete live Resolve connector.

## Shared report envelope

Every engine report should carry:
- `schema_version` and `engine_version`
- `engine` and `project_id`
- `status` (complete, partial, blocked, failed)
- `inputs_inspected` and `limitations`
- `evidence` with kind, source and locator where available
- `confidence` where a judgement is made

Unknown values stay null/unknown. Missing upstream data reduces only the dependent analysis; it must not be fabricated.

## Integration rules

- Project IDs must agree. A mismatch is a blocking warning for cross-project joins.
- Shot IDs are opaque stable identifiers. Never infer chronology from IDs.
- Engine 2 must preserve supplied references and process them before discovery in hybrid mode.
- A reference is inspiration/evidence, never an instruction to alter the timeline.
- Engine 3 remains advisory; manual editor overrides take precedence.
- The live DaVinci Resolve timeline remains the authority for any future write or IDEA MATRIX-initiated render. If a fresh live timeline cannot be inspected, block writes/renders. Native manual Resolve rendering remains independent.

## Next implementation gates

1. Recover Engine 1 scaffold into the source tree and verify its archive contents; then implement actual media inspection subsystems.
2. Extend Engine 2 to consume Engine 1 shot/sequence needs and emit traceable target matches. Add real, optional discovery and analysis adapters.
3. Add cross-engine integration tests using fixed fixtures and manually annotated expected outputs.
4. Only after report integration is stable, implement a read-only Resolve connector and live timeline fingerprinting.
5. Add explicitly approved marker/write operations behind the Live Timeline Authority guard.

## Completion criteria for the integration milestone

- All three engines are importable from the source tree.
- Versioned schemas validate all three report types.
- A fixture can pass through E1 report → E2 matching report → E3 blueprint without manual field renaming.
- Project mismatch, missing evidence, missing providers and unsupported capabilities are reported honestly.
- Editor overrides survive the pipeline.
- No timeline write or render can occur without a fresh, matching live timeline inspection and explicit approval.
