import sys
import pathlib
import unittest
import csv
import io
import tempfile
from unittest.mock import patch

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import federated_search as module


class FederatedSearchTests(unittest.TestCase):
    def test_cli_requires_authorization_before_any_provider_call(self):
        with patch.object(module, "run_provider") as run, patch("sys.stderr", new=io.StringIO()):
            with self.assertRaises(SystemExit):
                module.main(["--query", "private", "--providers", "openalex"])
        run.assert_not_called()

    def test_cli_refuses_existing_output_before_network(self):
        with tempfile.TemporaryDirectory() as td:
            target = pathlib.Path(td) / "results.json"
            target.write_text("keep me", encoding="utf-8")
            with patch.object(module, "run_provider") as run, patch("sys.stderr", new=io.StringIO()):
                with self.assertRaises(SystemExit):
                    module.main(["--allow-network", "--query", "test", "--output", str(target)])
            run.assert_not_called()
            self.assertEqual(target.read_text(encoding="utf-8"), "keep me")

    def test_cli_authorized_search_preserves_persian(self):
        output = io.StringIO()
        with patch.object(module, "run_provider", return_value=([], {"status": "success"})) as run, patch("sys.stdout", new=output):
            self.assertEqual(module.main(["--allow-network", "--providers", "crossref", "--query", "پژوهش می‌روم"]), 0)
        self.assertEqual(run.call_args.args[1], "پژوهش می‌روم")
        self.assertIn("پژوهش می‌روم", output.getvalue())

    def test_reject_unapproved_or_insecure_destinations_before_request(self):
        for url in (
            "http://api.openalex.org/works",
            "https://api.openalex.org.attacker.example/works",
            "https://api.openalex.org@attacker.example/works",
            "https://api.openalex.org:8443/works",
            "https://localhost/works",
        ):
            with self.subTest(url=url), patch.object(module.urllib.request, "build_opener") as build:
                with self.assertRaises(module.ProviderError):
                    module.fetch_bytes(url)
                build.assert_not_called()

    def test_approved_provider_requests_are_bounded(self):
        with patch.object(module.urllib.request, "build_opener") as build:
            response = build.return_value.open.return_value.__enter__.return_value
            response.read.return_value = b"{}"
            self.assertEqual(module.fetch_bytes("https://api.openalex.org/works", timeout=3), b"{}")
            self.assertIsInstance(build.call_args.args[0], module.RejectRedirects)
            response.read.assert_called_once_with(16 * 1024 * 1024 + 1)

    def test_redirects_refused_even_with_provider_header(self):
        request = module.urllib.request.Request("https://api.semanticscholar.org/graph/v1/paper/search", headers={"x-api-key": "fixture"})
        handler = module.RejectRedirects()
        for destination in ("https://attacker.example/", "http://api.semanticscholar.org/", "https://api.semanticscholar.org/new"):
            with self.subTest(destination=destination), self.assertRaises(module.ProviderError):
                handler.redirect_request(request, None, 302, "Found", {}, destination)

    def test_csv_neutralizes_formulas_but_preserves_persian(self):
        records = [module.make_record("test", "=1+1", authors=["@unsafe"], abstract="پژوهش می‌روم")]
        row = next(csv.DictReader(io.StringIO(module.csv_text(records))))
        self.assertEqual(row["title"], "'=1+1")
        self.assertEqual(row["authors"], "'@unsafe")
        self.assertEqual(row["abstract"], "پژوهش می‌روم")
        self.assertEqual(records[0]["title"], "=1+1")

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

    def test_pubmed_uses_registered_environment_identity(self):
        from unittest.mock import patch
        with patch.dict(module.os.environ, {"NCBI_EMAIL": "registered@example.org", "NCBI_TOOL": "RegisteredTool"}):
            with patch.object(module, "fetch_json", side_effect=[
                {"esearchresult": {"idlist": ["123"]}},
                {"result": {"uids": ["123"], "123": {"uid": "123", "title": "Example", "pubdate": "2024 Jan", "authors": []}}},
            ]) as fetch, patch.object(module.time, "sleep"):
                records = module.search_pubmed("example", 1, 10)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["identifiers"]["pmid"], "123")
        first_params = fetch.call_args_list[0].args[1]
        self.assertEqual(first_params["tool"], "RegisteredTool")
        self.assertEqual(first_params["email"], "registered@example.org")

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
