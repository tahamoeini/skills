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
    def make_docx(self, path: Path, document_xml: bytes = DOC_XML, styles_xml: bytes | None = None):
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
            archive.writestr("[Content_Types].xml", b'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"/>')
            archive.writestr("word/document.xml", document_xml)
            archive.writestr("word/styles.xml", styles_xml if styles_xml is not None else b'''<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/></w:style></w:styles>''')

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


    def test_detects_persian_rtl_alignment_and_neutral_language_conflicts(self):
        document = '''<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>
          <w:p><w:pPr><w:bidi w:val="0"/><w:jc w:val="left"/></w:pPr>
            <w:r><w:rPr><w:lang w:val="en-US"/></w:rPr><w:t>این متن فارسی است</w:t></w:r>
            <w:r><w:rPr><w:lang w:val="en-US"/></w:rPr><w:t xml:space="preserve">، </w:t></w:r>
            <w:r><w:rPr><w:lang w:val="en-US"/></w:rPr><w:t>example.com</w:t></w:r>
          </w:p></w:body></w:document>'''.encode("utf-8")
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "bad-layout.docx"
            self.make_docx(path, document)
            report = audit_docx(path)
            codes = {f["code"] for f in report["findings"]}
            self.assertIn("PERSIAN_PARAGRAPH_EXPLICIT_LTR", codes)
            self.assertIn("PERSIAN_PARAGRAPH_LEFT_ALIGNED", codes)
            self.assertIn("PERSIAN_RUN_LANGUAGE_CONFLICT", codes)
            self.assertIn("PERSIAN_NEUTRAL_RUN_LANGUAGE_CONFLICT", codes)
            self.assertEqual(report["metrics"]["likely_persian_paragraphs"], 1)

    def test_style_inheritance_prevents_false_direction_and_language_alarms(self):
        document = '''<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>
          <w:p><w:pPr><w:pStyle w:val="FaBody"/></w:pPr>
            <w:r><w:t>متن فارسی،</w:t></w:r>
            <w:r><w:t xml:space="preserve"> </w:t></w:r>
            <w:r><w:t>OpenAI</w:t></w:r>
          </w:p></w:body></w:document>'''.encode("utf-8")
        styles = '''<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
          <w:style w:type="paragraph" w:styleId="FaBase"><w:pPr><w:bidi/><w:jc w:val="both"/></w:pPr>
            <w:rPr><w:lang w:val="fa-IR" w:bidi="fa-IR"/></w:rPr></w:style>
          <w:style w:type="paragraph" w:styleId="FaBody"><w:basedOn w:val="FaBase"/></w:style>
        </w:styles>'''.encode("utf-8")
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "styled.docx"
            self.make_docx(path, document, styles_xml=styles)
            report = audit_docx(path)
            codes = {f["code"] for f in report["findings"]}
            self.assertFalse(any(code.startswith("PERSIAN_PARAGRAPH_") for code in codes))
            self.assertNotIn("PERSIAN_NEUTRAL_RUN_LANGUAGE_CONFLICT", codes)
            self.assertNotIn("PERSIAN_RUN_LANGUAGE_CONFLICT", codes)
            self.assertEqual(report["paragraph_alignments"].get("both"), 1)
            self.assertEqual(report["paragraph_directions"].get("rtl"), 1)

    def test_explicit_rtl_and_right_alignment_not_flagged(self):
        document = '''<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>
          <w:p><w:pPr><w:bidi/><w:jc w:val="right"/></w:pPr>
            <w:r><w:rPr><w:lang w:bidi="fa-IR"/></w:rPr><w:t>سلام کیان!</w:t></w:r>
          </w:p></w:body></w:document>'''.encode("utf-8")
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "right.docx"
            self.make_docx(path, document)
            report = audit_docx(path)
            codes = {f["code"] for f in report["findings"]}
            self.assertFalse(any(code.startswith("PERSIAN_PARAGRAPH_") for code in codes))
            self.assertNotIn("PERSIAN_RUN_LANGUAGE_CONFLICT", codes)

    def test_arabic_only_paragraph_is_not_automatically_persian(self):
        document = '''<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>
          <w:p><w:pPr><w:bidi w:val="0"/><w:jc w:val="left"/></w:pPr>
            <w:r><w:rPr><w:lang w:bidi="ar-SA"/></w:rPr><w:t>السلام عليكم</w:t></w:r>
          </w:p></w:body></w:document>'''.encode("utf-8")
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "arabic.docx"
            self.make_docx(path, document)
            report = audit_docx(path)
            codes = {f["code"] for f in report["findings"]}
            self.assertNotIn("PERSIAN_PARAGRAPH_EXPLICIT_LTR", codes)
            self.assertNotIn("PERSIAN_RUN_LANGUAGE_CONFLICT", codes)


    def test_default_paragraph_style_resolves_direction_alignment_and_language(self):
        document = '''<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>
          <w:p><w:r><w:t>این فارسی است.</w:t></w:r></w:p>
          </w:body></w:document>'''.encode("utf-8")
        styles = '''<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
          <w:style w:type="paragraph" w:default="1" w:styleId="Normal">
            <w:pPr><w:bidi/><w:jc w:val="both"/></w:pPr>
            <w:rPr><w:lang w:val="fa-IR" w:bidi="fa-IR"/></w:rPr>
          </w:style></w:styles>'''.encode("utf-8")
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "default-style.docx"
            self.make_docx(path, document, styles_xml=styles)
            report = audit_docx(path)
            codes = {f["code"] for f in report["findings"]}
            self.assertEqual(report["paragraph_directions"]["rtl"], 1)
            self.assertEqual(report["paragraph_alignments"]["both"], 1)
            self.assertFalse(any(code.startswith("PERSIAN_PARAGRAPH_") for code in codes))
            self.assertNotIn("PERSIAN_RUN_LANGUAGE_UNRESOLVED", codes)

    def test_neutral_run_with_english_val_even_when_bidi_fa_gets_review(self):
        document = '''<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>
          <w:p><w:pPr><w:bidi/><w:jc w:val="both"/></w:pPr>
            <w:r><w:rPr><w:lang w:val="fa-IR" w:bidi="fa-IR"/></w:rPr><w:t>کیان</w:t></w:r>
            <w:r><w:rPr><w:lang w:val="en-US" w:bidi="fa-IR"/></w:rPr><w:t xml:space="preserve">. </w:t></w:r>
          </w:p></w:body></w:document>'''.encode("utf-8")
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "neutral.docx"
            self.make_docx(path, document)
            codes = {f["code"] for f in audit_docx(path)["findings"]}
            self.assertIn("PERSIAN_NEUTRAL_RUN_LANGUAGE_CONFLICT", codes)
            self.assertNotIn("PERSIAN_PARAGRAPH_LEFT_ALIGNED", codes)

    def test_warns_when_latin_font_set_but_complex_script_font_unresolved(self):
        document = '''<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>
          <w:p><w:pPr><w:bidi/><w:jc w:val="both"/></w:pPr>
            <w:r><w:rPr><w:rFonts w:ascii="Arial"/><w:lang w:bidi="fa-IR"/></w:rPr>
              <w:t>این نوشته فارسی است</w:t></w:r>
          </w:p></w:body></w:document>'''.encode("utf-8")
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "font.docx"
            self.make_docx(path, document)
            codes = {f["code"] for f in audit_docx(path)["findings"]}
            self.assertIn("PERSIAN_COMPLEX_SCRIPT_FONT_UNRESOLVED", codes)


    def test_numeric_and_arabic_quoted_runs_are_not_neutral_language_conflicts(self):
        document = '''<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>
          <w:p><w:pPr><w:bidi/><w:jc w:val="both"/></w:pPr>
            <w:r><w:rPr><w:lang w:bidi="fa-IR" w:val="fa-IR"/></w:rPr><w:t>این متن فارسی است</w:t></w:r>
            <w:r><w:rPr><w:lang w:val="en-US"/></w:rPr><w:t>12.5</w:t></w:r>
            <w:r><w:rPr><w:lang w:bidi="ar-SA"/></w:rPr><w:t>السلام عليكم</w:t></w:r>
          </w:p></w:body></w:document>'''.encode("utf-8")
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "mixed.docx"
            self.make_docx(path, document)
            codes = {f["code"] for f in audit_docx(path)["findings"]}
            self.assertNotIn("PERSIAN_RUN_LANGUAGE_CONFLICT", codes)
            self.assertNotIn("PERSIAN_NEUTRAL_RUN_LANGUAGE_CONFLICT", codes)

    def test_latin_only_neutral_boundary_not_flagged(self):
        document = '''<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body>
          <w:p><w:pPr><w:bidi/><w:jc w:val="both"/></w:pPr>
            <w:r><w:rPr><w:lang w:bidi="fa-IR" w:val="fa-IR"/></w:rPr><w:t>این نوشته فارسی برای بررسی و آزمایش است</w:t></w:r>
            <w:r><w:t>API</w:t></w:r>
            <w:r><w:rPr><w:lang w:val="en-US"/></w:rPr><w:t xml:space="preserve"> </w:t></w:r>
            <w:r><w:t>URL</w:t></w:r>
          </w:p></w:body></w:document>'''.encode("utf-8")
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "latin-boundary.docx"
            self.make_docx(path, document)
            codes = {f["code"] for f in audit_docx(path)["findings"]}
            self.assertNotIn("PERSIAN_NEUTRAL_RUN_LANGUAGE_CONFLICT", codes)

if __name__ == "__main__":
    unittest.main()
