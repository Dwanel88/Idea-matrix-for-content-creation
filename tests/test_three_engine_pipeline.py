import tempfile, unittest
from engine.pipeline import IdeaMatrixInput, IdeaMatrixPipeline
from engine.shot_analysis.models import ShotAnalysisReport, Shot
from engine.reference_matching.models import ReferenceRecord
class FakeEngine1:
    def run(self,source,project_id=None):
        return ShotAnalysisReport(project_id=project_id,shots=[Shot("S0001",0,5,5,purpose="founder interview",findings=["close up talking head"])] ,limitations=["fixture provider"])
class ThreeEngineCoordinatorTests(unittest.TestCase):
    def test_missing_engine1_report_is_explicitly_partial(self):
        result=IdeaMatrixPipeline(engine1_pipeline=FakeEngine1()).run(IdeaMatrixInput(project_id="P1"))
        self.assertEqual(result.status,"partial"); self.assertIsNone(result.engine1_report)
        self.assertTrue(any("Engine 1 media analysis was not run" in x for x in result.limitations))
    def test_supplied_engine1_report_reaches_engine3(self):
        report={"schema_version":"1.0.0","engine":"shot_analysis","project_id":"P1","shots":[{"shot_id":"S001","findings":["review this shot"]}],"limitations":[]}
        result=IdeaMatrixPipeline(engine1_pipeline=FakeEngine1()).run(IdeaMatrixInput(project_id="P1",engine1_report=report))
        self.assertEqual(result.edit_blueprint["project_id"],"P1"); self.assertEqual(result.engine1_report["shots"][0]["shot_id"],"S001")
    def test_engine2_keeps_user_references_without_provider(self):
        ref=ReferenceRecord(reference_id="R1",source_type="user_provided",media_type="video",source_url="https://example.com/reference")
        result=IdeaMatrixPipeline(engine1_pipeline=FakeEngine1()).run(IdeaMatrixInput(project_id="P1",engine1_report={"project_id":"P1","shots":[]},supplied_references=[ref]))
        self.assertEqual(result.engine2_report["references"][0]["reference_id"],"R1")
    def test_media_source_runs_engine1_and_passes_shots_to_engine2(self):
        ref=ReferenceRecord(reference_id="R2",source_type="user_provided",media_type="video",title="Founder interview close up")
        result=IdeaMatrixPipeline(engine1_pipeline=FakeEngine1()).run(IdeaMatrixInput(project_id="P1",media_source="fixture.mp4",supplied_references=[ref]))
        self.assertEqual(result.engine1_report["shots"][0]["shot_id"],"S0001")
        self.assertTrue(result.engine2_report["matches"])
if __name__=="__main__": unittest.main()
