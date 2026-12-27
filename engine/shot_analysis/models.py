"""Stable, serializable Engine 1 report contracts."""
from __future__ import annotations
from dataclasses import asdict, dataclass, field
from typing import Any
@dataclass
class Shot:
    shot_id: str
    start_seconds: float
    end_seconds: float
    duration_seconds: float
    boundary_method: str = "unknown"
    boundary_confidence: float = 0.0
    purpose: str = "unknown"
    findings: list[str] = field(default_factory=list)
    evidence: list[dict[str, Any]] = field(default_factory=list)
    confidence: dict[str, str] = field(default_factory=lambda: {"level":"low","reason":"Only technical shot segmentation was performed."})
@dataclass
class Sequence:
    sequence_id: str
    shot_ids: list[str]
    start_seconds: float
    end_seconds: float
    diagnosis: list[str] = field(default_factory=list)
    evidence: list[dict[str, Any]] = field(default_factory=list)
@dataclass
class ShotAnalysisReport:
    schema_version: str = "1.0.0"
    engine: str = "shot_analysis"
    engine_version: str = "0.1.0"
    project_id: str | None = None
    source: str | None = None
    status: str = "partial"
    media: dict[str, Any] = field(default_factory=dict)
    shots: list[Shot] = field(default_factory=list)
    sequences: list[Sequence] = field(default_factory=list)
    inputs_inspected: list[str] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)
    evidence: list[dict[str, Any]] = field(default_factory=list)
    def to_dict(self) -> dict[str, Any]: return asdict(self)
