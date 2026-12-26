import importlib.util
import csv
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class MissionAssetTests(unittest.TestCase):
    def test_bidi_scanner_allows_zwnj_and_reports_override(self):
        scanner = load_module("check_bidi_controls", ROOT / "scripts" / "check_bidi_controls.py")
        self.assertEqual(scanner.scan_text("می‌روم"), [])
        found = scanner.scan_text("safe" + chr(0x202E) + "hidden")
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0][2], 0x202E)

    def test_persian_eval_fixture_is_valid_and_unmeasured(self):
        from jsonschema import Draft202012Validator
        schema = json.loads((ROOT / "evals" / "persian-schema.json").read_text(encoding="utf-8"))
        fixture = json.loads((ROOT / "evals" / "persian-cases.json").read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        Draft202012Validator(schema).validate(fixture)
        self.assertEqual(fixture["status"], "designed-not-measured")
        self.assertGreaterEqual(len(fixture["cases"]), 15)

    def test_requirement_template_separates_lifecycle_and_verification(self):
        from jsonschema import Draft202012Validator
        schema = json.loads((ROOT / "schemas" / "requirements.schema.json").read_text(encoding="utf-8"))
        fixture = json.loads((ROOT / "docs" / "templates" / "requirements.json").read_text(encoding="utf-8"))
        Draft202012Validator(schema).validate(fixture)
        requirement = fixture["requirements"][0]
        self.assertIn("lifecycle", requirement)
        self.assertIn("verification", requirement)

    def test_artifact_profiles_match_schema(self):
        from jsonschema import Draft202012Validator
        schema = json.loads((ROOT / "schemas" / "artifact-profile.schema.json").read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        paths = sorted((ROOT / "skills" / "artifact-acceptance-auditor" / "profiles").glob("*.json"))
        self.assertGreaterEqual(len(paths), 8)
        for path in paths:
            with self.subTest(profile=path.name):
                Draft202012Validator(schema).validate(json.loads(path.read_text(encoding="utf-8")))

    def test_decision_and_private_profile_examples_match_schemas(self):
        from jsonschema import Draft202012Validator
        pairs = (
            ("decision.schema.json", "docs/templates/decision.json"),
            ("private-user-profile.schema.json", "docs/private-user-profile.example.json"),
        )
        for schema_path, example_path in pairs:
            with self.subTest(schema=schema_path):
                schema = json.loads((ROOT / "schemas" / schema_path).read_text(encoding="utf-8"))
                example = json.loads((ROOT / example_path).read_text(encoding="utf-8"))
                Draft202012Validator.check_schema(schema)
                Draft202012Validator(schema).validate(example)

    def test_capability_matrix_accounts_for_all_34_items(self):
        path = ROOT / "docs" / "MASTER-CAPABILITY-TRACEABILITY.csv"
        with path.open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        ids = [row["capability_id"] for row in rows]
        self.assertEqual(len(ids), 34)
        self.assertEqual(len(set(ids)), 34)
        self.assertEqual(sum(item.startswith("U") for item in ids), 5)
        self.assertEqual(sum(item.startswith("N") for item in ids), 5)
        self.assertEqual(sum(item.startswith("P") for item in ids), 6)
        self.assertEqual(sum(item.startswith("I") for item in ids), 7)
        self.assertEqual(sum(item.startswith("S") for item in ids), 11)

    def test_bilingual_discovery_output_handles_legacy_console_encoding(self):
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "cp1252"
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "find_skills.py"), "--query", "Persian writing", "--limit", "5"],
            cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        candidates = json.loads(result.stdout)["candidates"]
        self.assertTrue(any(item["skill_id"] == "persian-language-editor" for item in candidates))

    def test_new_skills_have_activation_and_boundary_cases(self):
        new_skills = (
            "agent-state-and-handoff-manager", "artifact-acceptance-auditor", "verified-artifact-acquisition",
            "author-voice-calibrator", "visual-design-calibrator", "persian-language-editor",
            "persian-localization-engineer", "persian-ocr-and-text-recovery", "persian-academic-writing",
            "persian-translation-reviewer", "persian-speech-processing", "iranian-data-normalizer",
            "iranian-regulatory-research", "iranian-business-correspondence", "iranian-market-research",
            "iranian-administrative-process-research"
        )
        for skill in new_skills:
            with self.subTest(skill=skill):
                cases = (ROOT / "skills" / skill / "evals" / "test-cases.md").read_text(encoding="utf-8")
                self.assertIn("Should activate:** yes", cases)
                self.assertIn("Should activate:** no", cases)


if __name__ == "__main__":
    unittest.main()
