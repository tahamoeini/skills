import importlib.util
from pathlib import Path
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "profile_csv_structure.py"
spec = importlib.util.spec_from_file_location("profile_csv_structure", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class CsvStructureProfileTests(unittest.TestCase):
    def test_bom_crlf_ragged_rows_and_explicit_null_token(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.csv"
            path.write_bytes("\ufeffid,name,amount\r\n1,Ada,0\r\n2,,N/A\r\n3".encode("utf-8"))
            result = module.profile(path, null_tokens=["N/A"])
        self.assertEqual(result["rows"], 3)
        self.assertEqual(result["header"], ["id", "name", "amount"])
        self.assertEqual(result["rows_with_wrong_width"], 1)
        self.assertEqual(result["columns_profile"][1]["blank_cells"], 1)
        self.assertEqual(result["columns_profile"][2]["missing_positions_from_short_rows"], 1)
        self.assertEqual(result["columns_profile"][2]["blank_cells"], 1)
        self.assertNotIn("Ada", str(result))

    def test_duplicate_and_blank_headers_are_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "headers.csv"
            path.write_text("id,id,\n1,2,3\n", encoding="utf-8")
            result = module.profile(path)
        self.assertEqual(result["duplicate_headers"], ["id"])
        self.assertEqual(result["blank_header_count"], 1)

    def test_empty_file_and_multichar_delimiter_fail_clearly(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "empty.csv"
            path.write_text("", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "empty"):
                module.profile(path)
            with self.assertRaisesRegex(ValueError, "one character"):
                module.profile(path, delimiter="||")


if __name__ == "__main__":
    unittest.main()
