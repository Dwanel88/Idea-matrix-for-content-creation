"""Read-only DaVinci Resolve adapter with live timeline fingerprinting."""
from __future__ import annotations
import hashlib,json
from datetime import datetime,timezone
from typing import Any
class ResolveConnectionError(RuntimeError): pass
class DaVinciResolveReadOnlyAdapter:
    def __init__(self,resolve=None): self._resolve=resolve
    def _connect(self):
        if self._resolve is not None: return self._resolve
        try: import DaVinciResolveScript
        except ImportError as e: raise ResolveConnectionError("DaVinciResolveScript is unavailable. Configure Resolve scripting API and PYTHONPATH.") from e
        app=DaVinciResolveScript.scriptapp("Resolve")
        if app is None: raise ResolveConnectionError("DaVinci Resolve is not running or scripting access is unavailable.")
        self._resolve=app; return app
    def capabilities(self):
        try: self._connect(); return {"connected":True,"timeline_read":True,"timeline_write":False,"render_control":False,"read_only":True}
        except ResolveConnectionError as e: return {"connected":False,"timeline_read":False,"timeline_write":False,"render_control":False,"read_only":True,"reason":str(e)}
    def inspect_active_timeline(self) -> dict[str,Any]:
        app=self._connect(); pm=app.GetProjectManager(); project=pm.GetCurrentProject() if pm else None
        if project is None: return {"state_scope":"unavailable","limitations":["No active Resolve project."]}
        timeline=project.GetCurrentTimeline()
        if timeline is None: return {"state_scope":"unavailable","project_id":project.GetName(),"limitations":["No active Resolve timeline."]}
        settings=timeline.GetSetting() or {}; clips=[]
        for track_type in ("video","audio"):
            for index in range(1,timeline.GetTrackCount(track_type)+1):
                for item in timeline.GetItemListInTrack(track_type,index) or []:
                    media=item.GetMediaPoolItem(); props=media.GetClipProperty() if media else {}
                    clips.append({"track_type":track_type,"track_index":index,"name":item.GetName(),"start_frame":item.GetStart(),"end_frame":item.GetEnd(),"duration":item.GetDuration(),"source":(props or {}).get("File Path")})
        payload={"project_name":project.GetName(),"timeline_name":timeline.GetName(),"timeline_start_frame":timeline.GetStartFrame(),"timeline_end_frame":timeline.GetEndFrame(),"frame_rate":settings.get("timelineFrameRate"),"clips":sorted(clips,key=lambda c:(c["track_type"],c["track_index"],c["start_frame"],c["name"]))}
        canonical=json.dumps(payload,sort_keys=True,separators=(",",":"),default=str)
        return {"state_scope":"live","project_id":payload["project_name"],"timeline_id":payload["timeline_name"],"fingerprint":hashlib.sha256(canonical.encode()).hexdigest(),"inspected_at":datetime.now(timezone.utc).isoformat(),"fingerprint_coverage":["project_name","timeline_name","timeline_range","frame_rate","track_clip_order","clip_names","clip_positions","source_paths"],"timeline":payload,"limitations":["Read-only adapter: timeline writes and render submission are unsupported.","Fingerprint excludes Fusion node state, grades, effects, transitions and source-file byte changes not reflected in exposed clip metadata."]}
    def apply_approved_operation(self,*args,**kwargs): raise RuntimeError("This adapter is read-only; no timeline operation was applied.")
    def submit_native_render(self,*args,**kwargs): raise RuntimeError("This adapter cannot initiate renders; render manually in Resolve.")
    def inspect_render_job(self,*args,**kwargs): raise RuntimeError("This adapter does not manage render jobs.")
