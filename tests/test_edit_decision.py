import unittest
from engine.edit_decision.models import DecisionInput
from engine.edit_decision.pipeline import EditDecisionPipeline
from engine.edit_decision.timeline_authority import TimelineAuthorityGuard
class Engine3Tests(unittest.TestCase):
    def test_finding_becomes_review(self):
        b=EditDecisionPipeline().run(DecisionInput(engine1_report={"shots":[{"shot_id":"S001","findings":["repeated information"]}]})); self.assertEqual(b.decisions[0].action,"REVIEW"); self.assertTrue(b.decisions[0].approval_required)
    def test_reference_is_advisory(self):
        b=EditDecisionPipeline().run(DecisionInput(engine2_report={"matches":[{"match_id":"M1","reference_id":"R1","rationale":"Strong rhythm"}]})); self.assertEqual(len(b.creative_direction["reference_informed"]),1); self.assertEqual(len(b.decisions),0)
    def test_manual_override_supersedes(self):
        b=EditDecisionPipeline().run(DecisionInput(engine1_report={"shots":[{"shot_id":"S1","findings":["issue"]}]},editor_overrides=[{"target_id":"S1","action":"KEEP"}])); self.assertEqual(b.decisions[0].status,"overridden")
    def test_missing_live_state_is_advisory(self):
        b=EditDecisionPipeline().run(DecisionInput()); self.assertTrue(any("Live Resolve" in x for x in b.limitations))
    def test_guard_blocks_saved_and_changed(self):
        g=TimelineAuthorityGuard(); self.assertFalse(g.inspect_for_operation(expected_fingerprint="a",current_state={"state_scope":"saved_only","fingerprint":"a"}).allowed)
        r=g.inspect_for_operation(expected_fingerprint="a",current_state={"state_scope":"live","fingerprint":"b"},operation_is_destructive=True); self.assertFalse(r.allowed); self.assertTrue(r.changed_since_snapshot)
    def test_guard_allows_matching_live(self):
        self.assertTrue(TimelineAuthorityGuard().inspect_for_operation(expected_fingerprint="a",current_state={"state_scope":"live","fingerprint":"a"}).allowed)
if __name__=="__main__": unittest.main()
