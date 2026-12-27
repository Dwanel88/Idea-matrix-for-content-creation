"""Pacing diagnostics; no universal target cut rate is imposed."""
from __future__ import annotations
from statistics import median

class PacingAnalyzer:
    def analyze(self, shots: list[dict], brief: dict | None=None) -> dict:
        durations=[]; missing=[]; records=[]
        for shot in shots:
            sid=shot.get("shot_id")
            duration=shot.get("duration_seconds",shot.get("duration"))
            try: duration=float(duration)
            except (TypeError,ValueError): duration=None
            if duration is None or duration<=0: missing.append(sid); continue
            durations.append(duration); records.append({"shot_id":sid,"duration_seconds":duration})
        if not durations:
            return {"status":"insufficient_data","shot_durations":[],"median_duration_seconds":None,"flags":[],"missing_duration_shots":missing,"method":"descriptive_only"}
        med=median(durations); flags=[]
        for r in records:
            if r["duration_seconds"] >= max(med*2.5, med+3):
                flags.append({"shot_id":r["shot_id"],"type":"long_duration_review","observed_duration_seconds":r["duration_seconds"],"comparison_median_seconds":med,"interpretation":"Potential hold or pacing contrast; review against dialogue, emotion and narrative purpose before trimming."})
        return {"status":"descriptive","shot_durations":records,"median_duration_seconds":med,"flags":flags,"missing_duration_shots":missing,"method":"median-relative outlier screening; not an automatic cut recommendation","caveat":"Duration alone cannot establish whether a shot is too long or too short."}
