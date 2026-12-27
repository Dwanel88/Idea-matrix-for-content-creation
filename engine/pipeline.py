"""Top-level orchestration boundary for the three specialist engines.

Engine 1 media analysis is injected as a report until its media-processing
implementation is restored. This coordinator never fabricates that report.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from engine.edit_decision.models import DecisionInput
from engine.edit_decision.pipeline import EditDecisionPipeline
from engine.reference_matching.config import Engine2Config
from engine.reference_matching.pipeline import ReferenceMatchingPipeline
from engine.reference_matching.providers import ProviderRegistry


@dataclass
class IdeaMatrixInput:
    project_id: str | None = None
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
    """Coordinate E1 report → E2 reference report → E3 edit blueprint."""

    def __init__(
        self,
        engine2_config: Engine2Config | None = None,
        provider_registry: ProviderRegistry | None = None,
        engine3_pipeline: EditDecisionPipeline | None = None,
    ):
        self.engine2 = ReferenceMatchingPipeline(engine2_config, provider_registry)
        self.engine3 = engine3_pipeline or EditDecisionPipeline()

    def run(self, data: IdeaMatrixInput) -> IdeaMatrixResult:
        e1 = data.engine1_report
        e2 = self.engine2.run(
            supplied=data.supplied_references,
            query=data.discovery_query,
            project_id=data.project_id,
        )
        e2_dict = e2.to_dict()
        e3_input = DecisionInput(
            project_id=data.project_id,
            brief=data.brief,
            engine1_report=e1 or {},
            engine2_report=e2_dict,
            timeline_state=data.timeline_state,
            constraints=data.constraints,
            editor_overrides=data.editor_overrides,
        )
        blueprint = self.engine3.run(e3_input).to_dict()
        limitations = list(e2_dict.get("limitations", []))
        limitations.extend(blueprint.get("limitations", []))
        if e1 is None:
            limitations.append(
                "Engine 1 media analysis was not run: no Engine 1 report was supplied. "
                "The coordinator does not infer footage findings."
            )
        status = "partial" if limitations or e1 is None else "complete"
        return IdeaMatrixResult(
            project_id=data.project_id,
            engine1_report=e1,
            engine2_report=e2_dict,
            edit_blueprint=blueprint,
            status=status,
            limitations=list(dict.fromkeys(limitations)),
        )
