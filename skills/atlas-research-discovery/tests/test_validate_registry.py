import importlib.util
import pathlib
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "validate_registry.py"
SPEC = importlib.util.spec_from_file_location("validate_registry", SCRIPT)
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class RegistryValidationTests(unittest.TestCase):
    def test_valid_minimal_registry(self):
        payload = {
            "schema_version": "1.0.0",
            "sources": [{
                "id": "sample-source",
                "name": "Sample Source",
                "category": "academic",
                "url": "https://example.org",
                "access": "public",
                "automation": "manual_or_browser",
                "resource_types": ["papers"],
                "notes": "Example only.",
                "status": "candidate",
                "api_docs": None,
            }] * 20,
        }
        errors = module.validate_registry(payload)
        self.assertTrue(any("Duplicate source id" in error for error in errors))

    def test_real_registry_is_valid(self):
        path = pathlib.Path(__file__).resolve().parents[1] / "references" / "source-registry.json"
        import json
        payload = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(module.validate_registry(payload), [])


if __name__ == "__main__":
    unittest.main()
