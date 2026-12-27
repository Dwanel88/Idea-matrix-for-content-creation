"""Top-level coordinator for the three specialist engines."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any
from engine.edit_decision.models import DecisionInput
from engine.edit_decision.pipeline import EditDecisionPipeline
from engine.reference_matching.config import Engine2Config
from engine.reference_matching.pipeline import ReferenceMatchingPipeline
from engine.reference_matching.providers import ProviderRegistry
from engine.shot_analysis.pipeline import ShotAnalysisPipeline

@dataclass
class IdeaMatrixInput:
    project_id: str | None = None
    media_source: str | None = None
    engine1_report: dict[str, Any] | None = None
    supplied_references: list[Any] = field(default_factory=list)
    discovery_query: str | None = None
    brief: dict[str, Any] = field(default_factory=dict)
    constraints: dict[str, Any] = field(default_factory=dict)
    timeline_state: dict[str, Any] = field(default_factory=dict)
    editor_overrides: list[dict[str, Any]] = field(default_factory=list)

@dataclass
class IdeaMatrixResult:
    project_id: str | None
    engine1_report: dict[str, Any] | None
    engine2_report: dict[str, Any]
    edit_blueprint: dict[str, Any]
    status: str
    limitations: list[str]

class IdeaMatrixPipeline:
    def __init__(self, engine1_pipeline=None, engine2_config=None, provider_registry=None, engine3_pipeline=None):
        self.engine1=engine1_pipeline or ShotAnalysisPipeline()
        self.engine2=ReferenceMatchingPipeline(engine2_config,provider_registry)
        self.engine3=engine3_pipeline or EditDecisionPipeline()
    def run(self,data: IdeaMatrixInput) -> IdeaMatrixResult:
        e1=data.engine1_report
        if e1 is None and data.media_source:
            e1=self.engine1.run(data.media_source,data.project_id).to_dict()
        e2=self.engine2.run(supplied=data.supplied_references,query=data.discovery_query,project_id=data.project_id,engine1_report=e1).to_dict()
        blueprint=self.engine3.run(DecisionInput(project_id=data.project_id,brief=data.brief,engine1_report=e1 or {},engine2_report=e2,timeline_state=data.timeline_state,constraints=data.constraints,editor_overrides=data.editor_overrides)).to_dict()
        limitations=list(e2.get("limitations",[]))+list(blueprint.get("limitations",[]))
        if e1 is None: limitations.append("Engine 1 media analysis was not run: supply media_source or engine1_report.")
        if e1 and e1.get("project_id") not in (None,data.project_id): limitations.append("Engine 1 project_id differs from coordinator project_id; cross-engine joins require review.")
        status="partial" if limitations or e1 is None else "complete"
        return IdeaMatrixResult(data.project_id,e1,e2,blueprint,status,list(dict.fromkeys(limitations)))
