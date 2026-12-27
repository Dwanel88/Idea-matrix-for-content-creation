"""Render provenance comparison contract; no renderer is implemented here."""
from dataclasses import dataclass
from typing import Any
@dataclass
class RenderVerification:
    status: str
    reasons: list[str]
    def to_dict(self): return {"status":self.status,"reasons":self.reasons}
class RenderVerifier:
    def compare(self, timeline: dict | None, render: dict | None) -> RenderVerification:
        if not timeline or timeline.get("state_scope")!="live": return RenderVerification("unverified",["A live Resolve timeline snapshot was not supplied."])
        if not render: return RenderVerification("unverified",["Render job/output provenance was not supplied."])
        reasons=[]
        if not render.get("completed"): reasons.append("Render completion is not confirmed.")
        if render.get("timeline_fingerprint") != timeline.get("fingerprint"): reasons.append("Render provenance fingerprint does not match the inspected live timeline.")
        if render.get("timeline_id") != timeline.get("timeline_id"): reasons.append("Render target timeline does not match the inspected timeline.")
        if not render.get("output_path"): reasons.append("Output path is missing.")
        return RenderVerification("mismatch" if reasons else "matched",reasons or ["Render provenance matches the supplied live timeline snapshot."])
