"""Engine 3 end-to-end planning orchestration; advisory until approved Resolve execution."""
from .contracts import normalize_engine1, normalize_engine2, validate_project_consistency
from .models import DecisionInput, EditBlueprint, TimelineProvenance
from .planner import DecisionPlanner
from .story_architecture import StoryArchitecture
from .pacing import PacingAnalyzer
from .creative_direction import CreativeDirectionPlanner
from .feasibility import FeasibilityChecker
from .final_audit import FinalVideoAudit
class EditDecisionPipeline:
    def __init__(self, planner=None):
        self.planner=planner or DecisionPlanner(); self.story=StoryArchitecture(); self.pacing=PacingAnalyzer(); self.direction=CreativeDirectionPlanner(); self.feasibility=FeasibilityChecker(); self.audit=FinalVideoAudit()
    def run(self, data: DecisionInput) -> EditBlueprint:
        e1=normalize_engine1(data.engine1_report); e2=normalize_engine2(data.engine2_report)
        decisions=self.planner.build(e1,e2); overrides={str(x.get("target_id")):x for x in data.editor_overrides if isinstance(x,dict) and x.get("target_id")}
        for d in decisions:
            if d.target_id in overrides: d.status="overridden"; d.rationale="Superseded by an editor override; editor authority takes precedence."
        state=data.timeline_state or {}; limitations=[]
        if not data.engine1_report: limitations.append("Engine 1 report not supplied; shot-level analysis is unavailable.")
        if not data.engine2_report: limitations.append("Engine 2 report not supplied; reference-informed analysis is unavailable.")
        if state.get("state_scope")!="live": limitations.append("Live Resolve timeline was not verified; blueprint is advisory and cannot authorize timeline writes or IDEA MATRIX-initiated renders.")
        limitations.extend(e1.get("limitations",[]) or []); limitations.extend(e2.get("limitations",[]) or [])
        warnings=validate_project_consistency(data.project_id,e1,e2); limitations.extend(warnings)
        matches=e2.get("matches",[])
        reference_direction={"reference_informed":[{"match_id":m.get("match_id"),"reference_id":m.get("reference_id"),"target_shot_ids":m.get("target_shot_ids",[]),"rationale":m.get("rationale"),"borrow":m.get("borrow",[]),"avoid":m.get("avoid",[]),"confidence":m.get("confidence")} for m in matches]}
        story=self.story.build(data.brief,e1["shots"],e1["sequences"]); pacing=self.pacing.analyze(e1["shots"],data.brief)
        direction=self.direction.build(data.brief,e1,e2,data.constraints); direction["reference_matches"]=reference_direction["reference_informed"]
        feasibility=self.feasibility.evaluate(decisions,data.constraints,state)
        provenance=TimelineProvenance(project_id=state.get("project_id") or data.project_id,timeline_id=state.get("timeline_id"),fingerprint=state.get("fingerprint"),inspected_at=state.get("inspected_at"),state_scope=state.get("state_scope","not_supplied"),fingerprint_coverage=state.get("fingerprint_coverage",[]),limitations=state.get("limitations",[]))
        blueprint=EditBlueprint(project_id=data.project_id,creative_direction=direction,sequence_plan=[story],decisions=decisions,timeline_provenance=provenance,limitations=limitations)
        # Attach analytical subsystems without changing the stable decision contract.
        blueprint.sequence_plan.append({"type":"pacing_analysis","result":pacing})
        blueprint.sequence_plan.append({"type":"feasibility","result":feasibility})
        blueprint.sequence_plan.append({"type":"final_audit_template","result":self.audit.run()})
        return blueprint
