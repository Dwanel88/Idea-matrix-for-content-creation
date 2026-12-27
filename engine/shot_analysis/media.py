"""Local media inspection using FFprobe and optional OpenCV/FFmpeg."""
from __future__ import annotations
import json, re, shutil, subprocess
from pathlib import Path
from typing import Any
class MediaInspectionError(RuntimeError): pass
class FFprobe:
    def __init__(self, executable: str = "ffprobe"):
        self.executable = shutil.which(executable) or (executable if Path(executable).exists() else None)
    def inspect(self, source: str) -> dict[str, Any]:
        if not self.executable: raise MediaInspectionError("FFprobe is required but was not found on PATH.")
        p = subprocess.run([self.executable,"-v","error","-show_streams","-show_format","-of","json",source],capture_output=True,text=True,timeout=60)
        if p.returncode: raise MediaInspectionError(p.stderr.strip() or "FFprobe could not inspect this media.")
        try: data=json.loads(p.stdout)
        except json.JSONDecodeError as e: raise MediaInspectionError("FFprobe returned invalid JSON.") from e
        streams=data.get("streams",[]); video=next((s for s in streams if s.get("codec_type")=="video"),{})
        audio=[s for s in streams if s.get("codec_type")=="audio"]; fmt=data.get("format",{})
        duration=float(fmt.get("duration") or video.get("duration") or 0)
        if not video: raise MediaInspectionError("No video stream was found in the supplied media.")
        rate=video.get("avg_frame_rate") or video.get("r_frame_rate") or "0/1"
        try:
            n,d=rate.split("/"); fps=float(n)/float(d) if float(d) else 0
        except (ValueError, ZeroDivisionError): fps=0
        return {"path":str(Path(source).resolve()),"duration_seconds":duration,"width":video.get("width"),"height":video.get("height"),"frame_rate":fps,"frame_rate_raw":rate,"frame_count":video.get("nb_frames"),"video_codec":video.get("codec_name"),"audio_stream_count":len(audio),"audio_codecs":[s.get("codec_name") for s in audio],"format":fmt.get("format_name")}
class SceneDetector:
    def __init__(self, threshold: float = 0.32, sample_fps: float = 2.0):
        if not 0 < threshold <= 1: raise ValueError("threshold must be in (0, 1].")
        if sample_fps <= 0: raise ValueError("sample_fps must be positive.")
        self.threshold=threshold; self.sample_fps=sample_fps
    def detect(self, source: str, duration: float) -> list[dict[str, Any]]:
        try: import cv2
        except ImportError: return self._ffmpeg_detect(source)
        cap=cv2.VideoCapture(source)
        if not cap.isOpened(): raise MediaInspectionError("OpenCV could not open the video.")
        fps=cap.get(cv2.CAP_PROP_FPS) or 0; step=max(1,int(fps/self.sample_fps)) if fps else 1
        prev=None; boundaries=[]; frame_no=0
        try:
            while True:
                ok,frame=cap.read()
                if not ok: break
                if frame_no % step == 0:
                    small=cv2.resize(frame,(64,36)); gray=cv2.cvtColor(small,cv2.COLOR_BGR2GRAY)
                    hist=cv2.calcHist([gray],[0],None,[32],[0,256]); cv2.normalize(hist,hist)
                    if prev is not None:
                        delta=float(cv2.compareHist(prev,hist,cv2.HISTCMP_BHATTACHARYYA))
                        if delta >= self.threshold:
                            t=frame_no/fps if fps else 0
                            if 0 < t < duration: boundaries.append({"seconds":round(t,3),"score":round(min(delta,1),4),"method":"opencv_histogram_candidate"})
                    prev=hist
                frame_no+=1
        finally: cap.release()
        return self._dedupe(boundaries)
    def _ffmpeg_detect(self, source: str) -> list[dict[str, Any]]:
        exe=shutil.which("ffmpeg")
        if not exe: raise MediaInspectionError("Shot detection requires OpenCV or FFmpeg; install one and retry.")
        cmd=[exe,"-hide_banner","-i",source,"-vf",f"select='gt(scene,{self.threshold})',showinfo","-an","-f","null","-"]
        p=subprocess.run(cmd,capture_output=True,text=True,timeout=3600)
        times=[float(x) for x in re.findall(r"pts_time:([0-9.]+)",p.stderr)]
        hits=[{"seconds":t,"score":None,"method":"ffmpeg_scene_candidate"} for t in times if t>0]
        if p.returncode not in (0,255) and not hits: raise MediaInspectionError(p.stderr[-1000:] or "FFmpeg scene detection failed.")
        return self._dedupe(hits)
    @staticmethod
    def _dedupe(items):
        out=[]
        for item in sorted(items,key=lambda x:x["seconds"]):
            if not out or item["seconds"]-out[-1]["seconds"]>0.20: out.append(item)
        return out
