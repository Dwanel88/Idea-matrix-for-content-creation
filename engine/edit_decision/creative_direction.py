"""Translate evidence and reference guidance into post-production instructions."""
class CreativeDirectionPlanner:
    def build(self, brief: dict, engine1: dict, engine2: dict, constraints: dict) -> dict:
        ref=engine2.get("creative_direction",{}) or {}
        return {
          "story_and_audience":{"brief":brief,"audience":brief.get("audience"),"message":brief.get("core_message"),"platform":brief.get("platform")},
          "preserve":list(ref.get("preserve",[]) or []), "improve":list(ref.get("improve",[]) or []),
          "experiment":list(ref.get("experiment",[]) or []), "exclusions":list(ref.get("exclusions",[]) or []),
          "visual_motion":{"recommendations":[],"status":"requires_evidence_and_editor_review"},
          "audio_sound":{"recommendations":[],"status":"requires_audio_inspection"},
          "colour_finishing":{"recommendations":[],"status":"requires_image_reference_or_grade_inspection"},
          "constraints":constraints,
          "reference_matches_are_inspiration_not_commands":True
        }
