import importlib.util
import pathlib
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "federated_search.py"
SPEC = importlib.util.spec_from_file_location("federated_search", SCRIPT)
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class FederatedSearchTests(unittest.TestCase):
    def test_clean_doi(self):
        self.assertEqual(module.clean_doi("https://doi.org/10.1000/ABC"), "10.1000/abc")
        self.assertEqual(module.clean_doi("doi:10.1000/ABC"), "10.1000/abc")

    def test_year_from_date_parts(self):
        self.assertEqual(module.year_from_date_parts({"date-parts": [[2024, 3, 5]]}), 2024)
        self.assertIsNone(module.year_from_date_parts({}))

    def test_reconstruct_abstract(self):
        inverted = {"world": [1], "hello": [0], "again": [2]}
        self.assertEqual(module.reconstruct_abstract(inverted), "hello world again")

    def test_make_record_does_not_infer_peer_review(self):
        record = module.make_record("test", "A title", doi="10.1000/ABC")
        self.assertEqual(record["doi"], "10.1000/abc")
        self.assertEqual(record["peer_review_status"], "unknown")
        self.assertEqual(record["verification_status"], "index_metadata_not_independent_verification")

    def test_arxiv_parser_marks_preprint(self):
        xml = """<?xml version="1.0"?>
        <feed xmlns="http://www.w3.org/2005/Atom">
          <entry>
            <id>https://arxiv.org/abs/2401.00001v1</id>
            <title>Example research title</title>
            <summary>Short abstract.</summary>
            <published>2024-01-01T00:00:00Z</published>
            <author><name>Example Author</name></author>
            <link title="pdf" type="application/pdf" href="https://arxiv.org/pdf/2401.00001"/>
          </entry>
        </feed>"""
        from unittest.mock import patch
        import xml.etree.ElementTree as ET
        with patch.object(module, "fetch_xml", return_value=ET.fromstring(xml)):
            records = module.search_arxiv("example", 10, 10)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["version_status"], "preprint")
        self.assertEqual(records[0]["peer_review_status"], "not_established_preprint")
        self.assertEqual(records[0]["pdf_url"], "https://arxiv.org/pdf/2401.00001")


if __name__ == "__main__":
    unittest.main()
