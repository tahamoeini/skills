import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from find_skills import instruction_index, rank, tokens


class DiscoveryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = json.loads((ROOT / "skills/REGISTRY.json").read_text(encoding="utf-8"))["skills"]
        cls.instructions = instruction_index(cls.records)
        cls.queries = json.loads((ROOT / "tests/discovery_queries.json").read_text(encoding="utf-8"))

    def test_every_package_has_a_designed_discovery_query(self):
        self.assertEqual(set(self.queries), {r["skill_id"] for r in self.records})
        for skill, query in self.queries.items():
            with self.subTest(skill=skill):
                candidates = rank(self.records, query, instructions=self.instructions)[:5]
                self.assertIn(skill, [r["skill_id"] for r in candidates])
                self.assertIn(skill, [r["skill_id"] for r in rank(self.records, query)[:5]])
                for candidate in candidates:
                    self.assertTrue((ROOT / candidate["main_file"]).is_file())

    def test_normalizes_persian_query_only(self):
        self.assertEqual(tokens("راست‌چين كلمه"), tokens("راست چین کلمه"))

    def test_no_meaningless_candidate(self):
        self.assertEqual(rank(self.records, "zzunmatchedxxword"), [])

    def test_tool_and_task_persian_format_route(self):
        for query, expected in [
            ("Persian Excel spreadsheet RTL punctuation", "multilingual-document-formatter-qa"),
            ("تغییر زبان نقطه ورد", "persian-document-formatter-qa"),
            ("تغيير زبان پاورپوينت فارسي", "multilingual-document-formatter-qa"),
        ]:
            with self.subTest(query=query):
                self.assertIn(expected, [r["skill_id"] for r in rank(self.records, query)[:3]])
