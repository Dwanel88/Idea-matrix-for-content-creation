# Engine 1 — Operational status

## Implemented in this milestone
- Local FFprobe metadata inspection: video/audio streams, duration, dimensions, frame rate and codecs.
- Candidate scene segmentation using OpenCV histogram comparison when installed, with an FFmpeg fallback.
- Stable shot IDs, time ranges, evidence locators and temporal sequence grouping.
- Optional visual-intelligence provider protocol; provider claims remain separately sourced evidence.
- Deterministic tests for segmentation, grouping and configuration.

## Deliberate limits
This is a working technical media-inspection engine, not a complete semantic film-analysis system. Without a configured visual-intelligence provider it does not claim to understand people, objects, composition, story, emotion, camera movement, continuity or intended shot purpose. Scene-change detections are candidates and require editorial review. Audio is inspected at stream/codec level only; no transcription or acoustic analysis is performed.

## Runtime requirements
- Python 3.11+
- FFprobe on PATH (FFmpeg distribution)
- OpenCV Python package recommended; FFmpeg executable is used as fallback.

Install OpenCV with: python -m pip install opencv-python
