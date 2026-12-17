import importlib.util
import pathlib
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "deduplicate_records.py"
SPEC = importlib.util.spec_from_file_location("deduplicate_records", SCRIPT)
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class DeduplicateTests(unittest.TestCase):
    def test_same_doi_is_merged(self):
        records = [
            {"provider": "openalex", "title": "A study", "doi": "https://doi.org/10.1/ABC", "authors": ["A B"], "year": 2024},
            {"provider": "crossref", "title": "A study", "doi": "10.1/abc", "authors": ["A B"], "year": 2024},
        ]
        result = module.deduplicate(records)
        self.assertEqual(result["unique_record_count"], 1)
        self.assertEqual(result["exact_duplicate_group_count"], 1)
        self.assertEqual(set(result["unique_records"][0]["providers"]), {"openalex", "crossref"})

    def test_no_doi_exact_metadata_match_is_merged(self):
        records = [
            {"provider": "a", "title": "The Same Study!", "authors": ["Jane Doe"], "year": 2020},
            {"provider": "b", "title": "the same study", "authors": ["Jane Doe"], "year": 2020},
        ]
        result = module.deduplicate(records)
        self.assertEqual(result["unique_record_count"], 1)

    def test_different_dois_are_preserved(self):
        records = [
            {"provider": "a", "title": "A study", "doi": "10.1/a", "authors": ["Jane Doe"], "year": 2020},
            {"provider": "b", "title": "A study", "doi": "10.1/b", "authors": ["Jane Doe"], "year": 2020},
        ]
        result = module.deduplicate(records)
        self.assertEqual(result["unique_record_count"], 2)
        self.assertEqual(result["possible_version_group_count"], 1)


if __name__ == "__main__":
    unittest.main()
