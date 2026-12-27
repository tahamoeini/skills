from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_dependencies
import check_skillspector_coverage


class SecurityChecksTests(unittest.TestCase):
    def setUp(self):
        self.skill = {
            "name": "example",
            "execution_successful": True,
            "analysis_completeness": {"is_complete": True},
            "metadata": {"llm_requested": False, "skillspector_version": "2.14.0"},
            "suppressed_count": 0,
        }
        self.report = {
            "execution_successful": True,
            "analysis_completeness": {"is_complete": True},
            "skills_omitted": 0,
            "skills_output_omitted": 0,
            "skill_count": 1,
            "skills_scanned": 1,
            "skills": [self.skill],
        }

    def test_complete_report_passes_coverage_check(self):
        check_skillspector_coverage.validate(self.report, {"example"})

    def test_coverage_rejects_missing_skills_and_suppressions(self):
        for change in (
            {"skills_omitted": 1}, {"skills": []}, {"skill_count": 2},
            {"analysis_completeness": {"is_complete": False}},
            {"skills": [{**self.skill, "suppressed_count": 1}]},
            {"skills": [{**self.skill, "name": "other"}]},
            {"skills": [{**self.skill, "metadata": {"llm_requested": True}}]},
        ):
            with self.subTest(change=change), self.assertRaises(ValueError):
                check_skillspector_coverage.validate({**self.report, **change}, {"example"})

    def test_bad_dependency_declaration_fails_cleanly(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "requirements.txt"
            path.write_text("--index-url invalid\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "plain package requirement"):
                check_dependencies.parse(path)
            path.write_text("lxml==6.2.1\nlxml==6.2.1\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate dependency"):
                check_dependencies.parse(path)


if __name__ == "__main__":
    unittest.main()
