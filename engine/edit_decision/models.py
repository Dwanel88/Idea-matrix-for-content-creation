"""Dependency-light Engine 3 data contracts."""
from __future__ import annotations
from dataclasses import asdict, dataclass, field
from typing import Any, Literal
Action = Literal["KEEP","TRIM","EXTEND","MOVE","REMOVE","REPLACE","REORDER","ENHANCE","REVIEW"]
Priority = Literal["critical","high","medium","low"]
ConfidenceLevel = Literal["high","medium","low"]
EvidenceKind = Literal["observed","provided","inferred","assumption","recommendation","unverified"]
@dataclass
class Evidence:
    kind: EvidenceKind
    statement: str
    source_id: str | None = None
    locator: str | None = None
@dataclass
class Confidence:
    level: ConfidenceLevel = "low"
    reason: str = "Insufficient supporting evidence."
@dataclass
class DecisionInput:
    project_id: str | None = None
    brief: dict[str, Any] = field(default_factory=dict)
    engine1_report: Any = field(default_factory=dict)
    engine2_report: Any = field(default_factory=dict)
    timeline_state: dict[str, Any] = field(default_factory=dict)
    constraints: dict[str, Any] = field(default_factory=dict)
    editor_overrides: list[dict[str, Any]] = field(default_factory=list)
    final_audit_evidence: dict[str, Any] = field(default_factory=dict)
@dataclass
class EditDecision:
    decision_id: str
    target_id: str
    target_type: Literal["shot","sequence","timeline"] = "shot"
    action: Action = "REVIEW"
    rationale: str = ""
    expected_benefit: str = ""
    trade_offs: list[str] = field(default_factory=list)
    implementation: list[str] = field(default_factory=list)
    evidence: list[Evidence] = field(default_factory=list)
    priority: Priority = "medium"
    confidence: Confidence = field(default_factory=Confidence)
    approval_required: bool = True
    status: Literal["proposed","approved","rejected","overridden","blocked","superseded"] = "proposed"
    source_decision_ids: list[str] = field(default_factory=list)
@dataclass
class TimelineProvenance:
    project_id: str | None = None
    timeline_id: str | None = None
    fingerprint: str | None = None
    inspected_at: str | None = None
    state_scope: Literal["live","saved_only","partial","unavailable","not_supplied"] = "not_supplied"
    fingerprint_coverage: list[str] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)
@dataclass
class EditBlueprint:
    schema_version: str = "1.0.0"
    engine: str = "edit_decision"
    engine_version: str = "0.2.0"
    project_id: str | None = None
    creative_direction: dict[str, Any] = field(default_factory=dict)
    sequence_plan: list[dict[str, Any]] = field(default_factory=list)
    decisions: list[EditDecision] = field(default_factory=list)
    timeline_provenance: TimelineProvenance = field(default_factory=TimelineProvenance)
    approval_policy: str = "hybrid"
    resolve_execution_mode: str = "assisted"
    limitations: list[str] = field(default_factory=list)
    def to_dict(self) -> dict[str, Any]: return asdict(self)
