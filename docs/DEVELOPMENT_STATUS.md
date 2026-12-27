# IDEA MATRIX development status

Status labels are distinct:
- **Implemented:** source code exists.
- **Tested:** automated tests have actually run successfully.
- **Operational:** validated against real media and the target application workflow.

| Capability | Implemented | Tested | Operational |
|---|---:|---:|---:|
| Engine 1 FFprobe media inspection | Yes | Mocked contract tests | Requires local FFprobe/media validation |
| Engine 1 candidate shot segmentation | Yes | Deterministic fixture tests | Requires comparison with annotated footage |
| Engine 1 semantic visual analysis | Provider interface only | No provider integration test | No |
| Engine 2 supplied-reference ingestion | Yes | Coordinator tests | Yes for metadata ingestion |
| Engine 2 shot-specific matching | Yes, metadata-only | Deterministic unit tests | Metadata matching only |
| Engine 2 automatic discovery | Provider interface only | No concrete provider | No |
| Engine 2 visual reference analysis | Provider interface only | No concrete analyzer | No |
| Engine 3 advisory blueprint | Yes | Existing CI on earlier commits | Advisory planning only |
| Resolve live timeline inspection | Read-only adapter | Mocked API contract tests | Requires Resolve installation and scripting access |
| Approved timeline writes / render orchestration | Not implemented | No | No |
| Final render verification | Provenance foundation only | Limited earlier tests | No visual comparison |

## Live Timeline Authority
The current Resolve timeline is authoritative. No IDEA MATRIX timeline write or initiated render is allowed unless a concrete adapter can inspect the active live timeline, calculate a fresh fingerprint, verify it matches the expected fingerprint, and receive explicit approval. If any check is unavailable, block the operation. The current Resolve adapter is read-only. Native manual Resolve rendering remains independent.

## Independent test record
The new tests use deterministic fake media and a fake Resolve scripting object. They test contracts and logic without requiring Resolve, FFmpeg or OpenCV. They do not validate decoding of real camera footage, accuracy of scene detection, semantic understanding, or a real Resolve installation. CI status must be checked for the latest commit before describing the full suite as passed.


## Latest verified CI run
- Workflow: IDEA MATRIX tests
- Run: 52089179135
- Tested commit: 29aef8a58a11f540fe2d8d31344d7ee7af3409a9
- Result: passed on Python 3.11, 3.12 and 3.13.
- Scope: 22 unit/contract tests per Python version, including the pre-existing Engine 3 tests and new Engine 1, Engine 2 matching, coordinator and Resolve read-only adapter tests.
- This is an independent hosted CI run. It is not a real-footage validation or a test against an installed DaVinci Resolve instance.
