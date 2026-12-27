import unittest
from engine.reference_matching.shot_matching import match_shots_to_references
class ReferenceMatchingTests(unittest.TestCase):
    def test_matches_only_overlapping_supplied_metadata(self):
        e1={"shots":[{"shot_id":"S001","purpose":"founder talking head","findings":["close up interview"]}]}
        refs=[{"reference_id":"R1","title":"Founder interview close up","techniques":["talking head"]}]
        matches=match_shots_to_references(e1,refs,0.1)
        self.assertEqual(matches[0]["target_shot_ids"],["S001"]); self.assertIn("metadata",matches[0]["rationale"])
    def test_no_match_without_textual_evidence(self):
        self.assertEqual(match_shots_to_references({"shots":[{"shot_id":"S1"}]},[{"reference_id":"R1"}]),[])
if __name__=="__main__": unittest.main()
