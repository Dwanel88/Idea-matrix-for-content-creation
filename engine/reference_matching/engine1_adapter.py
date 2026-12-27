"""Adapter boundary for Engine 1 reports; preserve supplied shot IDs verbatim."""
def extract_shot_ids(engine1_report):
    return [s["shot_id"] for s in engine1_report.get("shots",[]) if isinstance(s,dict) and isinstance(s.get("shot_id"),str)]
