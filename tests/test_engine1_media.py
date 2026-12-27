import tempfile, unittest
from engine.shot_analysis.pipeline import ShotAnalysisPipeline, ShotAnalysisConfig
from engine.shot_analysis.models import Shot
class FakeProbe:
    def inspect(self, source): return {"path":source,"duration_seconds":10.0,"width":1920,"height":1080,"frame_rate":25.0,"audio_stream_count":1}
class FakeDetector:
    def detect(self, source, duration): return [{"seconds":4.0,"score":0.8,"method":"fixture"}]
class Engine1Tests(unittest.TestCase):
    def test_segments_are_stable_and_cover_duration(self):
        with tempfile.NamedTemporaryFile(suffix=".mp4") as f: report=ShotAnalysisPipeline(probe=FakeProbe(),detector=FakeDetector()).run(f.name,"P1")
        self.assertEqual([s.shot_id for s in report.shots],["S0001","S0002"]); self.assertEqual(report.shots[0].duration_seconds,4.0); self.assertEqual(report.shots[-1].end_seconds,10.0); self.assertEqual(report.status,"partial"); self.assertTrue(report.limitations)
    def test_sequence_groups_by_temporal_gap_only(self):
        p=ShotAnalysisPipeline(ShotAnalysisConfig(sequence_gap_seconds=1.0)); groups=p._sequences([Shot("S1",0,2,2),Shot("S2",2,4,2),Shot("S3",8,9,1)])
        self.assertEqual(len(groups),2); self.assertEqual(groups[0].shot_ids,["S1","S2"])
    def test_config_rejects_negative_sequence_gap(self):
        with self.assertRaises(ValueError): ShotAnalysisConfig(sequence_gap_seconds=-1)
if __name__=="__main__": unittest.main()
