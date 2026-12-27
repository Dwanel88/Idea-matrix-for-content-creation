"""Engine 3 orchestration and structured blueprint generation."""
from .models import DecisionInput, EditBlueprint, TimelineProvenance
from .planner import DecisionPlanner
class EditDecisionPipeline:
    def __init__(self, planner=None): self.planner = planner or DecisionPlanner()
    def run(self, data: DecisionInput) -> EditBlueprint:
        e1 = data.engine1_report or {}; e2 = data.engine2_report or {}
        decisions = self.planner.build(e1, e2)
        overrides = {str(x.get("target_id")): x for x in data.editor_overrides if isinstance(x, dict) and x.get("target_id")}
        for d in decisions:
            if d.target_id in overrides:
                d.status = "overridden"; d.rationale = "Superseded by an editor override; the editor's timeline state takes precedence."
        matches = e2.get("matches", []) if isinstance(e2, dict) else []
        direction = {"preserve": [], "improve": [], "experiment": [], "reference_informed": []}
        for match in matches:
            if isinstance(match, dict): direction["reference_informed"].append({"match_id": match.get("match_id"), "reference_id": match.get("reference_id"), "rationale": match.get("rationale"), "borrow": match.get("borrow", []), "avoid": match.get("avoid", []), "confidence": match.get("confidence")})
        state = data.timeline_state or {}
        provenance = TimelineProvenance(project_id=state.get("project_id") or data.project_id, timeline_id=state.get("timeline_id"), fingerprint=state.get("fingerprint"), inspected_at=state.get("inspected_at"), state_scope=state.get("state_scope", "not_supplied"), fingerprint_coverage=state.get("fingerprint_coverage", []), limitations=state.get("limitations", []))
        limitations = []
        if not e1: limitations.append("Engine 1 report not supplied; shot-level decisions are unavailable.")
        if not e2: limitations.append("Engine 2 report not supplied; reference-informed direction is unavailable.")
        if provenance.state_scope != "live": limitations.append("Live Resolve timeline was not verified; blueprint is advisory and cannot authorize timeline writes or renders.")
        return EditBlueprint(project_id=data.project_id, creative_direction=direction, decisions=decisions, timeline_provenance=provenance, limitations=limitations)
