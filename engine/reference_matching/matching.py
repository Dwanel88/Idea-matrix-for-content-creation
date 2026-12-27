"""Deterministic explainable scoring; unknown dimensions are excluded, not guessed."""
from .config import Engine2Config
from .models import MatchScore

DIMS = ("creative_storytelling","visual_composition","editing_technique","emotional_relevance",
        "technical_feasibility","brief_platform_fit","source_reliability")

def score_match(values: dict[str, float | None], config: Engine2Config) -> MatchScore:
    config.validate()
    known_weight = weighted = 0.0
    clean = {}
    for key in DIMS:
        value = values.get(key)
        if value is not None:
            if not 0 <= value <= 1: raise ValueError(f"{key} must be between 0 and 1")
            weight = config.score_weights.get(key, 0)
            weighted += value * weight
            known_weight += weight
        clean[key] = value
    return MatchScore(total=round(weighted / known_weight, 4) if known_weight else None, **clean)

def rank_matches(matches, threshold=0.0):
    eligible = [m for m in matches if m.score.total is not None and m.score.total >= threshold]
    return sorted(eligible, key=lambda m: m.score.total, reverse=True)
