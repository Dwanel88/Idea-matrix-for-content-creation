"""Deterministic, conservative decision synthesis from Engine 1/2 reports."""
from .models import Confidence, EditDecision, Evidence
class DecisionPlanner:
    def build(self, engine1: dict, engine2: dict) -> list[EditDecision]:
        decisions = []
        shots = engine1.get("shots", []) if isinstance(engine1, dict) else []
        for shot in shots:
            if not isinstance(shot, dict): continue
            sid = shot.get("shot_id") or shot.get("segment_id")
            if not sid: continue
            findings = shot.get("findings", []) or shot.get("issues", [])
            if not findings:
                decisions.append(EditDecision(decision_id=f"DEC-{sid}-KEEP", target_id=sid, action="KEEP", rationale="No actionable problem was supplied for this shot; preserve it pending broader sequence review.", evidence=[Evidence("provided", "Engine 1 supplied no actionable findings for this shot.", "engine1", sid)], confidence=Confidence("low", "Absence of a reported issue is not proof that the shot is optimal.")))
                continue
            for index, finding in enumerate(findings, 1):
                if isinstance(finding, str): statement, kind = finding, "provided"
                elif isinstance(finding, dict):
                    statement = str(finding.get("statement") or finding.get("description") or finding.get("issue") or "Unspecified finding")
                    kind = finding.get("evidence_kind", "provided")
                    if kind not in {"observed","provided","inferred","assumption","recommendation","unverified"}: kind = "provided"
                else: continue
                decisions.append(EditDecision(decision_id=f"DEC-{sid}-{index:02d}", target_id=sid, action="REVIEW", rationale=statement, expected_benefit="Resolve the documented issue while preserving the shot's narrative function.", implementation=["Inspect the source and surrounding sequence.", "Choose a trim, replacement, enhancement or keep decision only after review."], evidence=[Evidence(kind, statement, "engine1", sid)], confidence=Confidence("medium", "Decision is grounded in a supplied finding; edit action remains for editor review.")))
        return decisions
