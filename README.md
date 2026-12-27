# IDEA MATRIX — Modular Creative Direction & Video Production System

IDEA MATRIX is a modular, evidence-led system for video analysis, creative direction, reference research, edit planning and DaVinci Resolve-assisted post-production.

## Specialist engines
1. **Engine 1 — Shot-by-Shot Analysis:** local media probing, candidate scene segmentation, stable shot records and sequence grouping. Semantic visual interpretation is provider-driven.
2. **Engine 2 — Reference Matching:** preserve user-provided references first, optionally discover via registered providers, and match supplied shot/reference metadata with transparent low-confidence scores.
3. **Engine 3 — Edit Decision Engine:** combine footage intelligence, reference analysis and the brief into an evidence-backed advisory editing blueprint.

## Run
Python 3.11+ and FFprobe are required for media inspection. Install OpenCV for the recommended local scene detector; FFmpeg is used as a fallback.

```bash
python -m pip install opencv-python
python -m unittest discover -s tests -v
```

Run the pipeline from Python:

```python
from engine.pipeline import IdeaMatrixInput, IdeaMatrixPipeline

result = IdeaMatrixPipeline().run(IdeaMatrixInput(
    project_id="my-project",
    media_source="/path/to/video.mp4",
    discovery_query="cinematic founder interview",
    brief={"audience": "startup founders", "platform": "social"},
))
print(result.status)
print(result.edit_blueprint)
```

You can also pass an existing Engine 1 report instead of media_source, and register optional Engine 2 discovery/analyser providers. Supplied reference metadata is retained when no provider is configured. Matching is explicitly metadata-based; it is not a claim of visual similarity.

## Resolve integration
The read-only adapter at `engine/edit_decision/resolve_readonly.py` connects to an already-running DaVinci Resolve scripting API, inspects the active project/timeline and computes a fingerprint from exposed timeline metadata. It intentionally does not write to the timeline or start renders. Those operations remain blocked until a separately tested, explicit-approval implementation exists.

## Evidence and authority
- Automated cut boundaries are candidates, not guaranteed editorial shot boundaries.
- No semantic claims are made without a configured visual-intelligence provider.
- Missing providers and unavailable inputs are surfaced as limitations.
- The current live Resolve timeline remains authoritative. Never restore stale snapshots or overwrite manual changes.
- Native manual Resolve rendering remains independent of IDEA MATRIX.

## Development status
See [Development Status](./docs/DEVELOPMENT_STATUS.md), [Engine 1 status](./docs/ENGINE_1_OPERATIONAL_STATUS.md), [Integration Plan](./docs/ENGINE_INTEGRATION_PLAN.md), [Pipeline Contracts](./schemas/engine-pipeline-contracts.md), and [shared report envelope](./schemas/engine-report-envelope.schema.json).

This milestone adds a working local technical media-inspection path, metadata-based reference matching, three-engine orchestration and a read-only Resolve timeline adapter. It does **not** yet provide semantic AI video understanding, automatic reference web search, timeline editing, render control or visual render comparison.
