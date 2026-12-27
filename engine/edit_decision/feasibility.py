"""Check whether proposed creative work has declared prerequisites."""
class FeasibilityChecker:
    def evaluate(self, decisions, constraints: dict, timeline_state: dict) -> dict:
        findings=[]; capabilities=constraints.get("available_capabilities",[]); assets=constraints.get("available_assets",[])
        for d in decisions:
            action=getattr(d,"action",None)
            if action in {"REPLACE","EXTEND"} and not assets:
                findings.append({"decision_id":d.decision_id,"status":"unknown","reason":"Available source/replacement assets were not declared."})
            if timeline_state.get("state_scope")!="live" and action not in {"KEEP","REVIEW"}:
                findings.append({"decision_id":d.decision_id,"status":"blocked_for_execution","reason":"Live Resolve timeline not verified; recommendation remains advisory."})
        return {"status":"review_required" if findings else "no_declared_blockers","findings":findings,"available_capabilities":capabilities,"note":"Absence of a declared capability is unknown, not proof that it is unavailable."}
