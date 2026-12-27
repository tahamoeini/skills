import sys
import io
from unittest.mock import patch
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from docx_audit import audit_docx, main  # noqa: E402


DOC_XML = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    <w:p><w:pPr><w:bidi/></w:pPr><w:r><w:t>متن فارسی ي ك می‌خواهم ۱۲۳ ١٢٣ 123  دو  فاصله</w:t></w:r></w:p>
    <w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr><w:r><w:t>## Heading</w:t></w:r></w:p>
    <w:tbl><w:tblPr><w:bidiVisual/></w:tblPr><w:tr><w:tc><w:p><w:r><w:t>سلول</w:t></w:r></w:p></w:tc></w:tr></w:tbl>
    <w:sectPr/>
  </w:body>
</w:document>'''.encode("utf-8")


class DocxAuditTests(unittest.TestCase):
    def make_docx(self, path: Path, document_xml: bytes = DOC_XML):
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
            archive.writestr("[Content_Types].xml", b'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"/>')
            archive.writestr("word/document.xml", document_xml)
            archive.writestr("word/styles.xml", b'''<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/></w:style></w:styles>''')

    def test_report_refuses_existing_output(self):
        with tempfile.TemporaryDirectory() as td:
            source = Path(td) / "sample.docx"
            self.make_docx(source)
            output = Path(td) / "report.json"
            output.write_text("preserve", encoding="utf-8")
            with patch.object(sys, "argv", ["docx_audit", str(source), "--output", str(output)]), patch("sys.stderr", new=io.StringIO()):
                self.assertEqual(main(), 2)
            self.assertEqual(output.read_text(encoding="utf-8"), "preserve")

    def test_counts_structures_and_unicode_signals(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "sample.docx"
            self.make_docx(path)
            report = audit_docx(path)
            metrics = report["metrics"]
            self.assertEqual(metrics["paragraphs_total"], 3)
            self.assertEqual(metrics["tables_total"], 1)
            self.assertEqual(metrics["rows_total"], 1)
            self.assertEqual(metrics["cells_total"], 1)
            self.assertGreaterEqual(metrics["arabic_indic_digits"], 3)
            self.assertGreaterEqual(metrics["persian_digits"], 3)
            self.assertEqual(metrics["zwnj_u200c"], 1)
            codes = {item["code"] for item in report["findings"]}
            self.assertIn("ARABIC_YEH_U064A", codes)
            self.assertIn("ARABIC_KAF_U0643", codes)
            self.assertIn("DOUBLE_ASCII_SPACES", codes)
            self.assertIn("MARKDOWN_ARTIFACTS", codes)
            self.assertEqual(report["package"]["styles_part_present"], True)

    def test_samples_are_opt_in(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "sample.docx"
            self.make_docx(path)
            plain = audit_docx(path)
            sampled = audit_docx(path, include_samples=True)
            self.assertNotIn("samples", plain["findings"][0])
            self.assertTrue(any("samples" in item for item in sampled["findings"]))

    def test_rejects_non_docx_and_missing_main_part(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "sample.txt"
            path.write_text("not a docx", encoding="utf-8")
            with self.assertRaises(ValueError):
                audit_docx(path)
            path = Path(td) / "bad.docx"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("other.xml", b"<root/>")
            with self.assertRaises(ValueError):
                audit_docx(path)

    def test_rejects_dtd_beyond_four_kib(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "late-doctype.docx"
            xml = (b'<?xml version="1.0"?>' + b" " * 5000
                   + b'<!DOCTYPE w:document [<!ENTITY payload "boom">]>'
                   + b'<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body/></w:document>')
            self.make_docx(path, xml)
            with self.assertRaisesRegex(ValueError, "Unsafe DTD/entity"):
                audit_docx(path)

    def test_rejects_utf16_dtd_beyond_four_kib(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "late-utf16-doctype.docx"
            xml = ('<?xml version="1.0" encoding="UTF-16"?>' + " " * 5000
                   + '<!DOCTYPE w:document [<!ENTITY payload "boom">]>'
                   + '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body/></w:document>').encode("utf-16")
            self.make_docx(path, xml)
            with self.assertRaisesRegex(ValueError, "Unsafe DTD/entity"):
                audit_docx(path)

    def test_rejects_dtd(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "unsafe.docx"
            xml = b'<!DOCTYPE x [<!ENTITY x "boom">]><w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body/></w:document>'
            self.make_docx(path, xml)
            with self.assertRaises(ValueError):
                audit_docx(path)


if __name__ == "__main__":
    unittest.main()
