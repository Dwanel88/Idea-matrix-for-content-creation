"""Narrative structure proposals grounded in supplied shot metadata."""
from __future__ import annotations
from typing import Any

class StoryArchitecture:
    BEAT_HINTS={
      "hook":("hook","opening","attention"),"context":("context","establishing","introduction"),
      "development":("development","information","explanation","body"),"proof":("proof","demonstration","demo","evidence"),
      "reaction":("reaction","response","testimonial"),"payoff":("payoff","resolution","conclusion"),"cta":("cta","call to action")}
    def build(self, brief: dict, shots: list[dict], sequences: list[dict] | None=None) -> dict:
        beats=[]; unassigned=[]
        for shot in shots:
            sid=shot.get("shot_id")
            labels=[]
            for key,terms in self.BEAT_HINTS.items():
                haystack=" ".join(str(shot.get(k,"")) for k in ("purpose","role","function","description","narrative_function")).lower()
                if any(term in haystack for term in terms): labels.append(key)
            if labels: beats.append({"beat":labels[0],"shot_ids":[sid],"evidence":"provided","confidence":"medium"})
            else: unassigned.append(sid)
        supplied = sequences or []
        if supplied:
            return {"source":"engine1_sequence_analysis","sequence_groups":supplied,"beat_suggestions":beats,"unassigned_shot_ids":unassigned,"status":"review_required"}
        return {"source":"shot_metadata_only","sequence_groups":[],"beat_suggestions":beats,"unassigned_shot_ids":unassigned,"status":"provisional","note":"No explicit sequence structure supplied. Do not infer chronology or reorder shots from shot IDs alone."}
