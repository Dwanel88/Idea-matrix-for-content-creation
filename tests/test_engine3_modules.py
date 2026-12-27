import unittest
from engine.edit_decision.contracts import normalize_engine1, normalize_engine2
from engine.edit_decision.models import DecisionInput
from engine.edit_decision.pipeline import EditDecisionPipeline
from engine.edit_decision.render_verification import RenderVerifier
from engine.edit_decision.resolve_adapter import SafeResolveGateway
class FakeResolve:
    def __init__(self,state): self.state=state; self.applied=0
    def capabilities(self): return {"connected":True}
    def inspect_active_timeline(self): return self.state
    def apply_approved_operation(self,operation,expected_fingerprint): self.applied+=1; return {"ok":True}
    def submit_native_render(self,settings,expected_fingerprint): return {"queued":True}
    def inspect_render_job(self,job_id): return {"completed":True}
class Engine3ModuleTests(unittest.TestCase):
    def test_normalizers_accept_missing_optional_fields(self):
        self.assertEqual(normalize_engine1({"shots":[{"shot_id":"S1"}]})["shots"][0]["shot_id"],"S1")
        self.assertEqual(normalize_engine2({"matches":[{"match_id":"M1"}]})["matches"][0]["match_id"],"M1")
    def test_pipeline_builds_story_pacing_and_feasibility(self):
        b=EditDecisionPipeline().run(DecisionInput(engine1_report={"shots":[{"shot_id":"S1","purpose":"hook","duration_seconds":2.0}]}))
        self.assertGreaterEqual(len(b.sequence_plan),3)
        self.assertEqual(b.sequence_plan[1]["result"]["status"],"descriptive")
    def test_project_mismatch_is_reported(self):
        b=EditDecisionPipeline().run(DecisionInput(project_id="P1",engine1_report={"project_id":"P2","shots":[]}))
        self.assertTrue(any("not requested project" in x for x in b.limitations))
    def test_safe_gateway_requires_approval_and_fresh_live_state(self):
        fake=FakeResolve({"state_scope":"live","fingerprint":"f1","timeline_id":"T1"}); gateway=SafeResolveGateway(fake)
        with self.assertRaises(PermissionError): gateway.apply({}, "f1", False)
        with self.assertRaises(RuntimeError): gateway.apply({}, "old", True)
        self.assertEqual(fake.applied,0)
    def test_render_verifier_detects_mismatch(self):
        result=RenderVerifier().compare({"state_scope":"live","fingerprint":"a","timeline_id":"T"},{"completed":True,"timeline_fingerprint":"b","timeline_id":"T","output_path":"x.mp4"})
        self.assertEqual(result.status,"mismatch")
if __name__=="__main__": unittest.main()
