import json
from pathlib import Path
def export_json(report,destination=None):
    payload=json.dumps(report.to_dict(),indent=2,ensure_ascii=False)
    if destination is not None: Path(destination).write_text(payload+"\n",encoding="utf-8")
    return payload
