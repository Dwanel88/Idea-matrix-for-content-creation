"""Evidence-constrained shot-to-reference matching based on supplied metadata only."""
from __future__ import annotations
import re
from typing import Any
from .models import ReferenceMatch, MatchScore, Confidence
_PLACEHOLDERS={"none","null","unknown","n/a","na","not assessed",""}
def _tokens(value: Any) -> set[str]:
    if value is None: return set()
    if isinstance(value,dict): value=list(value.values())
    if isinstance(value,(list,tuple,set)):
        tokens=set()
        for item in value: tokens.update(_tokens(item))
        return tokens
    raw=str(value).strip().lower()
    if raw in _PLACEHOLDERS: return set()
    return {x for x in re.findall(r"[a-z0-9]+",raw) if len(x)>2 and x not in _PLACEHOLDERS}
def match_shots_to_references(engine1_report: dict[str,Any] | None, references: list[dict[str,Any]], min_score: float=0.15) -> list[dict[str,Any]]:
    if not engine1_report: return []
    matches=[]
    for shot in engine1_report.get("shots",[]):
        shot_text=_tokens([shot.get("purpose"),shot.get("findings"),shot.get("description"),shot.get("visual_observations"),shot.get("requirements")])
        if not shot_text: continue
        for ref in references:
            obs=ref.get("observations",{}) if isinstance(ref,dict) else {}
            ref_text=_tokens([ref.get("title"),ref.get("techniques"),obs])
            if not ref_text: continue
            overlap=shot_text & ref_text; union=shot_text | ref_text
            score=len(overlap)/len(union) if union else 0.0
            if score < min_score: continue
            rid=ref.get("reference_id")
            match=ReferenceMatch(match_id=f"M{len(matches)+1:04d}",reference_id=rid,target_shot_ids=[shot.get("shot_id")],match_categories=["textual_metadata_similarity"],score=MatchScore(total=round(score,4),creative_storytelling=round(score,4)),rationale="Matched overlapping terms in supplied shot descriptions and reference metadata; this is a metadata match, not visual similarity.",application="Review the reference manually before adopting any technique.",borrow=sorted(overlap),evidence=[{"kind":"provided","statement":"Terms overlap between supplied shot metadata and supplied reference metadata.","source_id":rid}],priority="medium",confidence=Confidence(level="low",reason="Deterministic text overlap only; no image or video semantics were evaluated."))
            matches.append({"match_id":match.match_id,"reference_id":match.reference_id,"target_shot_ids":match.target_shot_ids,"target_sequence_ids":match.target_sequence_ids,"match_categories":match.match_categories,"score":match.score.__dict__,"rationale":match.rationale,"application":match.application,"borrow":match.borrow,"avoid":match.avoid,"evidence":match.evidence,"priority":match.priority,"confidence":match.confidence.__dict__})
    return matches
