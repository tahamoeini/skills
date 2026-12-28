from pathlib import Path
from contextlib import redirect_stderr
import io
from unittest.mock import patch
import sys
import tempfile
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from typography_audit import audit, main, A, W, S, T


class TypographyAuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def package(self, suffix, parts):
        p = self.root / ("fixture" + suffix)
        with zipfile.ZipFile(p, "w") as z:
            for name, xml in parts.items():
                z.writestr(name, xml)
        return p

    def test_pptx_neutral_language_and_notes(self):
        ns = A[1:-1]
        xml = f'<a:root xmlns:a="{ns}"><a:p><a:pPr rtl="1" algn="just"/><a:r><a:rPr lang="fa-IR"/><a:t>متن</a:t></a:r><a:r><a:rPr lang="en-US"/><a:t>. </a:t></a:r><a:r><a:rPr lang="fa-IR"/><a:t>فارسی</a:t></a:r><a:r><a:rPr lang="en-US"/><a:t>https://example.invalid/a</a:t></a:r></a:p></a:root>'
        p = self.package(".pptx", {"ppt/slides/slide1.xml": xml, "ppt/notesSlides/notesSlide1.xml": xml})
        old = p.read_bytes()
        out = audit(p)
        self.assertEqual(len(out["parts"]), 2)
        for row in out["parts"].values():
            self.assertEqual(row["interior_neutral_runs_explicit_non_fa"], 1)
            self.assertEqual(row["explicit_justified_alignment"], 1)
            self.assertEqual(row["explicit_rtl"], 1)
        self.assertEqual(p.read_bytes(), old)

    def test_word_bidi_language_and_separate_alignment(self):
        xml = f'<w:document xmlns:w="{W[1:-1]}"><w:p><w:pPr><w:bidi/><w:jc w:val="left"/></w:pPr><w:r><w:rPr><w:lang w:val="en-US" w:bidi="fa-IR"/></w:rPr><w:t>فارسی</w:t></w:r></w:p></w:document>'
        p = self.package(".docx", {"word/document.xml": xml, "word/header1.xml": xml})
        for row in audit(p)["parts"].values():
            self.assertEqual(row["arabic_script_runs_explicit_fa"], 1)
            self.assertEqual(row["explicit_rtl"], 1)
            self.assertEqual(row["explicit_left_alignment"], 1)

    def test_excel_shared_strings_and_view(self):
        xml = f'<s:sst xmlns:s="{S[1:-1]}"><s:si><s:t>می‌روم</s:t></s:si></s:sst>'
        view = f'<s:worksheet xmlns:s="{S[1:-1]}"><s:sheetView rightToLeft="1"/></s:worksheet>'
        p = self.package(".xlsx", {"xl/sharedStrings.xml": xml, "xl/worksheets/sheet1.xml": view})
        r = audit(p)["parts"]
        self.assertEqual(r["xl/sharedStrings.xml"]["zwnj"], 1)
        self.assertEqual(r["xl/worksheets/sheet1.xml"]["explicit_rtl_sheet_views"], 1)

    def test_odf_lexical_and_text(self):
        p = self.package(".odt", {"content.xml": f'<t:p xmlns:t="{T[1:-1]}">می‌روم</t:p>'})
        self.assertEqual(audit(p)["parts"]["content.xml"]["zwnj"], 1)
        p = self.root / "fixture.md"
        p.write_text("می‌روم، test", encoding="utf-8")
        self.assertEqual(audit(p)["parts"]["text"]["mixed_units"], 1)

    def test_dtd_utf16_rejected(self):
        p = self.package(".pptx", {"ppt/slides/slide1.xml": '<!DOCTYPE x [<!ENTITY a "x">]><x>&a;</x>'.encode("utf-16")})
        with self.assertRaisesRegex(ValueError, "DTD"):
            audit(p)

    def test_unsupported_and_existing_report(self):
        p = self.root / "fixture.pdf"
        with self.assertRaisesRegex(ValueError, "unsupported"):
            audit(p)
        p = self.root / "fixture.txt"
        p.write_text("hello", encoding="utf-8")
        report = self.root / "report.json"
        report.write_text("old", encoding="utf-8")
        with patch.object(sys, "argv", ["typography_audit.py", str(p), "--output", str(report)]), redirect_stderr(io.StringIO()):
            self.assertNotEqual(main(), 0)
        self.assertEqual(report.read_text(), "old")
