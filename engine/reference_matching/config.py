from dataclasses import dataclass, field
from .models import DiscoveryMode

@dataclass
class Engine2Config:
    discovery_mode: DiscoveryMode = "hybrid"
    discover_when_user_references_exist: bool = True
    max_discovered_references: int = 12
    min_relevance_threshold: float = 0.45
    cloud_upload_allowed: bool = False
    retain_downloaded_media: bool = False
    enabled_providers: list[str] = field(default_factory=list)
    score_weights: dict[str, float] = field(default_factory=lambda: {
        "creative_storytelling": .25, "visual_composition": .20,
        "editing_technique": .15, "emotional_relevance": .15,
        "technical_feasibility": .10, "brief_platform_fit": .10,
        "source_reliability": .05})
    def validate(self):
        if self.max_discovered_references < 0: raise ValueError("max_discovered_references cannot be negative")
        if not 0 <= self.min_relevance_threshold <= 1: raise ValueError("threshold must be between 0 and 1")
        if any(v < 0 for v in self.score_weights.values()): raise ValueError("weights cannot be negative")
        if self.score_weights and abs(sum(self.score_weights.values()) - 1) > 1e-6:
            raise ValueError("score weights must sum to 1")
