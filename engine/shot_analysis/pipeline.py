"""Engine 1 media-to-report pipeline; semantic interpretation is provider-injected."""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Protocol
from .media import FFprobe, SceneDetector, MediaInspectionError
from .models import Shot, Sequence, ShotAnalysisReport
class ShotIntelligenceProvider(Protocol):
    provider_id: str
    def analyse_shot(self, source: str, shot: Shot, media: dict[str, Any]) -> dict[str, Any]: ...
@dataclass
class ShotAnalysisConfig:
    scene_threshold: float = 0.32
    sample_fps: float = 2.0
    sequence_gap_seconds: float = 1.5
    def __post_init__(self):
        if self.sequence_gap_seconds < 0: raise ValueError("sequence_gap_seconds cannot be negative")
class ShotAnalysisPipeline:
    def __init__(self, config: ShotAnalysisConfig | None = None, probe=None, detector=None, intelligence_provider: ShotIntelligenceProvider | None = None):
        self.config=config or ShotAnalysisConfig(); self.probe=probe or FFprobe(); self.detector=detector or SceneDetector(self.config.scene_threshold,self.config.sample_fps); self.intelligence_provider=intelligence_provider
    def run(self, source: str, project_id: str | None = None) -> ShotAnalysisReport:
        path=Path(source)
        if not path.exists() or not path.is_file(): raise FileNotFoundError(f"Media file not found: {source}")
        media=self.probe.inspect(str(path)); duration=float(media["duration_seconds"])
        if duration <= 0: raise MediaInspectionError("Media duration is unavailable or zero.")
        cuts=self.detector.detect(str(path),duration)
        points=[0.0]+[float(x["seconds"]) for x in cuts if 0 < float(x["seconds"]) < duration]+[duration]
        shots=[]
        for i,(start,end) in enumerate(zip(points,points[1:]),1):
            shot=Shot(shot_id=f"S{i:04d}",start_seconds=round(start,3),end_seconds=round(end,3),duration_seconds=round(end-start,3),boundary_method="scene_detection_candidate" if i>1 else "media_start",boundary_confidence=0.65 if i>1 else 1.0,findings=["Technical shot segment detected; visual meaning and narrative purpose have not been inferred."],evidence=[{"kind":"observed","statement":"Segment boundary derived from media start or automated scene-change candidate.","source_id":str(path),"locator":f"{start:.3f}s-{end:.3f}s"}])
            if self.intelligence_provider:
                enriched=self.intelligence_provider.analyse_shot(str(path),shot,media)
                shot.findings.extend(enriched.get("findings",[])); shot.evidence.extend(enriched.get("evidence",[])); shot.purpose=enriched.get("purpose","unknown"); shot.confidence=enriched.get("confidence",shot.confidence)
            shots.append(shot)
        sequences=self._sequences(shots); limitations=[]
        if not self.intelligence_provider: limitations.append("No visual-intelligence provider configured; framing, subject, story, emotion, continuity and purpose are not assessed.")
        limitations.append("Automated scene boundaries are candidate cuts; dissolves, overlays, speed changes and intentional continuous shots may require manual review.")
        return ShotAnalysisReport(project_id=project_id,source=str(path.resolve()),status="partial",media=media,shots=shots,sequences=sequences,inputs_inspected=["video_stream_metadata","audio_stream_metadata","sampled_video_frames_for_scene_detection"],limitations=limitations,evidence=[{"kind":"observed","statement":f"Inspected local media metadata and detected {len(cuts)} candidate scene changes.","source_id":str(path.resolve())}])
    def _sequences(self,shots):
        groups=[]
        for shot in shots:
            if not groups or shot.start_seconds-groups[-1][-1].end_seconds>self.config.sequence_gap_seconds: groups.append([shot])
            else: groups[-1].append(shot)
        return [Sequence(sequence_id=f"Q{i:04d}",shot_ids=[s.shot_id for s in group],start_seconds=group[0].start_seconds,end_seconds=group[-1].end_seconds,diagnosis=["Sequence grouping is based only on temporal proximity; narrative relationship is unassessed."]) for i,group in enumerate(groups,1)]
