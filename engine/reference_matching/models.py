"""Dependency-light Engine 2 contracts."""
from __future__ import annotations
from dataclasses import asdict, dataclass, field
from typing import Any, Literal

EvidenceKind = Literal["observed", "provided", "inferred", "assumption", "recommendation", "unverified"]
ConfidenceLevel = Literal["high", "medium", "low"]
Priority = Literal["critical", "high", "medium", "low"]
DiscoveryMode = Literal["provided_only", "discover_only", "hybrid"]

@dataclass
class Evidence:
    kind: EvidenceKind
    statement: str
    source_id: str | None = None
    locator: str | None = None

@dataclass
class Confidence:
    level: ConfidenceLevel = "low"
    reason: str = "Insufficient evidence."

@dataclass
class ReferenceSegment:
    segment_id: str
    start_seconds: float | None = None
    end_seconds: float | None = None
    start_timecode: str | None = None
    end_timecode: str | None = None
    boundary_status: Literal["confirmed", "inferred", "manual", "unknown"] = "unknown"
    observations: dict[str, Any] = field(default_factory=dict)

@dataclass
class ReferenceRecord:
    reference_id: str
    source_type: Literal["user_provided", "discovered", "generated", "unknown"] = "unknown"
    media_type: Literal["video", "image", "moodboard", "webpage", "text", "unknown"] = "unknown"
    title: str | None = None
    creator: str | None = None
    source_url: str | None = None
    local_asset_id: str | None = None
    retrieved_at: str | None = None
    source_verified: bool = False
    access_status: Literal["accessible", "inaccessible", "restricted", "not_checked", "unknown"] = "not_checked"
    licensing_status: Literal["licensed", "permission_required", "public_domain", "unknown", "not_applicable"] = "unknown"
    segments: list[ReferenceSegment] = field(default_factory=list)
    observations: dict[str, Any] = field(default_factory=dict)
    techniques: list[str] = field(default_factory=list)
    evidence: list[Evidence] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)
    confidence: Confidence = field(default_factory=Confidence)

@dataclass
class MatchScore:
    total: float | None = None
    creative_storytelling: float | None = None
    visual_composition: float | None = None
    editing_technique: float | None = None
    emotional_relevance: float | None = None
    technical_feasibility: float | None = None
    brief_platform_fit: float | None = None
    source_reliability: float | None = None

@dataclass
class ReferenceMatch:
    match_id: str
    reference_id: str
    target_shot_ids: list[str] = field(default_factory=list)
    target_sequence_ids: list[str] = field(default_factory=list)
    match_categories: list[str] = field(default_factory=list)
    score: MatchScore = field(default_factory=MatchScore)
    evidence: list[Evidence] = field(default_factory=list)
    rationale: str = ""
    application: str = ""
    borrow: list[str] = field(default_factory=list)
    avoid: list[str] = field(default_factory=list)
    requirements: list[str] = field(default_factory=list)
    trade_offs: list[str] = field(default_factory=list)
    priority: Priority = "medium"
    confidence: Confidence = field(default_factory=Confidence)

@dataclass
class CreativeDirection:
    preserve: list[str] = field(default_factory=list)
    improve: list[str] = field(default_factory=list)
    experiment: list[str] = field(default_factory=list)
    exclusions: list[str] = field(default_factory=list)

@dataclass
class ReferenceReport:
    schema_version: str = "1.0.0"
    engine: str = "reference_matching"
    engine_version: str = "0.1.0"
    project_id: str | None = None
    discovery_mode: DiscoveryMode = "hybrid"
    references: list[ReferenceRecord] = field(default_factory=list)
    matches: list[ReferenceMatch] = field(default_factory=list)
    creative_direction: CreativeDirection = field(default_factory=CreativeDirection)
    inputs_inspected: list[str] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)
    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
