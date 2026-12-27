"""Audit supplied export evidence; never claim to inspect media that was not supplied."""
class FinalVideoAudit:
    CHECKS=("brief_alignment","story_clarity","continuity","pacing","dialogue_intelligibility","music_and_mix","visual_consistency","typography_and_graphics","technical_export","timeline_export_match")
    def run(self, evidence: dict | None=None) -> dict:
        evidence=evidence or {}; results=[]
        for name in self.CHECKS:
            item=evidence.get(name)
            if item is None: results.append({"check":name,"status":"not_assessed","evidence":None})
            elif isinstance(item,dict): results.append({"check":name,"status":item.get("status","review_required"),"evidence":item.get("evidence"),"notes":item.get("notes")})
            else: results.append({"check":name,"status":"provided","evidence":item})
        return {"audit_version":"1.0.0","status":"incomplete" if any(x["status"]=="not_assessed" for x in results) else "review_required","checks":results,"limitations":["This audit evaluates supplied evidence only; it does not independently decode or watch an export.","Timeline/export equivalence requires trustworthy live timeline and render provenance."]}
