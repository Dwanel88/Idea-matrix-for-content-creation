"""Input normalization and validation for Engine 1/2 report contracts."""
from __future__ import annotations
from typing import Any

def as_mapping(value: Any) -> dict:
    if hasattr(value, "to_dict"): value = value.to_dict()
    elif hasattr(value, "__dataclass_fields__"):
        from dataclasses import asdict
        value = asdict(value)
    return value if isinstance(value, dict) else {}

def normalize_engine1(report: Any) -> dict:
    data = as_mapping(report)
    shots = data.get("shots", [])
    if not isinstance(shots, list): shots = []
    clean=[]
    for i, shot in enumerate(shots):
        shot=as_mapping(shot)
        sid=shot.get("shot_id") or shot.get("segment_id")
        if not sid: continue
        findings=shot.get("findings") or shot.get("issues") or shot.get("recommendations") or []
        if not isinstance(findings,list): findings=[findings]
        clean.append({**shot,"shot_id":str(sid),"findings":findings})
    sequences=data.get("sequences", data.get("sequence_analysis", []))
    return {"project_id":data.get("project_id"),"shots":clean,"sequences":sequences if isinstance(sequences,list) else [],"limitations":data.get("limitations",[]),"raw_schema_version":data.get("schema_version")}

def normalize_engine2(report: Any) -> dict:
    data=as_mapping(report)
    matches=data.get("matches",[])
    if not isinstance(matches,list): matches=[]
    clean=[]
    for match in matches:
        match=as_mapping(match)
        if not match.get("match_id") and not match.get("reference_id"): continue
        clean.append(match)
    return {"project_id":data.get("project_id"),"matches":clean,"references":data.get("references",[]) if isinstance(data.get("references",[]),list) else [],"creative_direction":as_mapping(data.get("creative_direction")),"limitations":data.get("limitations",[]),"raw_schema_version":data.get("schema_version")}

def validate_project_consistency(project_id: str | None, *reports: dict) -> list[str]:
    warnings=[]
    for index, report in enumerate(reports,1):
        source=report.get("project_id")
        if project_id and source and source != project_id:
            warnings.append(f"Input report {index} belongs to project {source!r}, not requested project {project_id!r}.")
    return warnings
