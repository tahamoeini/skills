import importlib.util
import pathlib
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "validate_registry.py"
SPEC = importlib.util.spec_from_file_location("validate_registry", SCRIPT)
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


def sample_source(index):
    return {
        "id": "sample-source-" + str(index),
        "name": "Sample Source " + str(index),
        "category": "scholarly-index",
        "url": "https://example" + str(index) + ".org",
        "access": "public",
        "automation": "manual_or_browser",
        "resource_types": ["papers"],
        "notes": "Synthetic test record.",
        "status": "candidate",
        "api_docs": None,
    }


class RegistryValidationTests(unittest.TestCase):
    def test_valid_minimal_registry(self):
        payload = {"schema_version": "1.0.0", "sources": [sample_source(i) for i in range(20)]}
        self.assertEqual(module.validate_registry(payload), [])

    def test_duplicate_source_id_is_rejected(self):
        first = sample_source(1)
        second = sample_source(2)
        second["id"] = first["id"]
        payload = {"schema_version": "1.0.0", "sources": [first, second] + [sample_source(i) for i in range(3, 21)]}
        errors = module.validate_registry(payload)
        self.assertTrue(any("Duplicate source id" in error for error in errors))

    def test_real_registry_is_valid(self):
        path = pathlib.Path(__file__).resolve().parents[1] / "references" / "source-registry.json"
        import json
        payload = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(module.validate_registry(payload), [])


if __name__ == "__main__":
    unittest.main()
