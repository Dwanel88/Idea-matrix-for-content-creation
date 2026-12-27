import unittest
from engine.edit_decision.resolve_readonly import DaVinciResolveReadOnlyAdapter
class FakeItem:
    def GetName(self): return "Interview"
    def GetStart(self): return 100
    def GetEnd(self): return 200
    def GetDuration(self): return 100
    def GetMediaPoolItem(self): return FakeMedia()
class FakeMedia:
    def GetClipProperty(self): return {"File Path":"C:/media/interview.mov"}
class FakeTimeline:
    def GetSetting(self): return {"timelineFrameRate":"25"}
    def GetName(self): return "Main"
    def GetStartFrame(self): return 0
    def GetEndFrame(self): return 300
    def GetTrackCount(self,t): return 1 if t=="video" else 0
    def GetItemListInTrack(self,t,i): return [FakeItem()] if t=="video" else []
class FakeProject:
    def GetName(self): return "Project"
    def GetCurrentTimeline(self): return FakeTimeline()
class FakeManager:
    def GetCurrentProject(self): return FakeProject()
class FakeResolve:
    def GetProjectManager(self): return FakeManager()
class ResolveReadOnlyTests(unittest.TestCase):
    def test_live_timeline_fingerprint_is_stable(self):
        a=DaVinciResolveReadOnlyAdapter(FakeResolve()).inspect_active_timeline()
        b=DaVinciResolveReadOnlyAdapter(FakeResolve()).inspect_active_timeline()
        self.assertEqual(a["state_scope"],"live"); self.assertEqual(a["fingerprint"],b["fingerprint"])
    def test_write_and_render_are_not_supported(self):
        a=DaVinciResolveReadOnlyAdapter(FakeResolve())
        with self.assertRaises(RuntimeError): a.apply_approved_operation({}, "x")
        with self.assertRaises(RuntimeError): a.submit_native_render({}, "x")
if __name__=="__main__": unittest.main()
