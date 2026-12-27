import unittest

from engine.pipeline import IdeaMatrixInput, IdeaMatrixPipeline


class ThreeEngineCoordinatorTests(unittest.TestCase):
    def test_missing_engine1_report_is_explicitly_partial(self):
        result = IdeaMatrixPipeline().run(IdeaMatrixInput(project_id="P1"))
        self.assertEqual(result.status, "partial")
        self.assertIsNone(result.engine1_report)
        self.assertTrue(any("no Engine 1 report" in x for x in result.limitations))

    def test_supplied_engine1_report_reaches_engine3(self):
        report = {
            "schema_version": "1.0.0",
            "engine": "shot_analysis",
            "project_id": "P1",
            "shots": [{"shot_id": "S001", "findings": ["review this shot"]}],
            "limitations": [],
        }
        result = IdeaMatrixPipeline().run(
            IdeaMatrixInput(project_id="P1", engine1_report=report)
        )
        self.assertEqual(result.edit_blueprint["project_id"], "P1")
        self.assertEqual(result.engine1_report["shots"][0]["shot_id"], "S001")

    def test_engine2_keeps_user_references_without_provider(self):
        from engine.reference_matching.models import ReferenceRecord
        reference = ReferenceRecord(
            reference_id="R1",
            source_type="user_provided",
            media_type="video",
            source_url="https://example.com/reference",
        )
        result = IdeaMatrixPipeline().run(
            IdeaMatrixInput(
                project_id="P1",
                engine1_report={"project_id": "P1", "shots": []},
                supplied_references=[reference],
            )
        )
        self.assertEqual(result.engine2_report["references"][0]["reference_id"], "R1")


if __name__ == "__main__":
    unittest.main()
