#!/usr/bin/env python3
"""Read-only Persian-candidate text and explicit-format audit; no renderer or repair engine."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zipfile

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
S = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
T = "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}"
MAX_PART = 16 * 1024 * 1024
MAX_TOTAL = 128 * 1024 * 1024
MAX_ENTRIES = 5000
NEUTRALS = set(" .,;:?!،؛؟()[]{}«»/-\u00a0\u202f\u200c")
PERSIAN_SPECIFIC = set("پچژگکی")
TEXT_EXT = {".txt", ".md", ".csv", ".tsv", ".tex"}
ZIP_EXT = {".docx", ".docm", ".pptx", ".pptm", ".xlsx", ".xlsm", ".odt", ".odp", ".ods"}


def script(text):
    # Arabic-script detection is deliberately NOT a language classifier.
    rtl = any(unicodedata.bidirectional(c) == "AL" and c.isalpha() for c in text)
    latin = any("LATIN" in unicodedata.name(c, "") and c.isalpha() for c in text)
    return "mixed" if rtl and latin else "arabic-script" if rtl else "latin" if latin else "neutral"


def lexical(text, counts):
    counts["text_units"] += 1
    kind = script(text)
    counts[kind + "_units"] += 1
    if kind not in {"arabic-script", "mixed"}:
        return
    if any(c in PERSIAN_SPECIFIC for c in text):
        counts["persian_candidate_units"] += 1
    for char, label in [("ي", "arabic_yeh"), ("ك", "arabic_kaf"), ("\u200c", "zwnj"),
                        ("\u200b", "zwsp"), ("\u00a0", "nbsp"), ("\u202f", "nnbsp"),
                        (",", "ascii_comma"), (";", "ascii_semicolon"), ("?", "ascii_question"),
                        (".", "period"), (":", "colon"), (" ", "space")]:
        counts[label] += text.count(char)
    counts["ascii_digits"] += sum("0" <= c <= "9" for c in text)
    counts["arabic_indic_digits"] += sum("\u0660" <= c <= "\u0669" for c in text)


def value(node, tag, attr):
    child = node.find(tag) if node is not None else None
    return child.get(attr) if child is not None else None


def check_paragraph(p, counts, fmt):
    if fmt == "word":
        ppr = p.find(W + "pPr")
        runs = [(r, "".join(t.text or "" for t in r.iter(W + "t"))) for r in p.iter(W + "r")]
        lang = lambda r: (value(r.find(W + "rPr"), W + "lang", W + "bidi"),
                          value(r.find(W + "rPr"), W + "lang", W + "val"))
        direction = ppr.find(W + "bidi") if ppr is not None else None
        rtl = None if direction is None else direction.get(W + "val", "1")
        align = value(ppr, W + "jc", W + "val")
    else:
        ppr = p.find(A + "pPr")
        runs = [(r, "".join(t.text or "" for t in r.iter(A + "t"))) for r in p
                if r.tag in {A + "r", A + "fld"}]
        def lang(r):
            props = r.find(A + "rPr")
            return (None, props.get("lang") if props is not None else None)
        rtl = ppr.get("rtl") if ppr is not None else None
        align = ppr.get("algn") if ppr is not None else None
    text = "".join(t for _, t in runs)
    lexical(text, counts)
    # No inference from one word, Arabic quotes or inherited language. Flag for review only.
    if script(text) not in {"arabic-script", "mixed"}:
        return
    counts["arabic_script_paragraphs"] += 1
    counts["explicit_rtl"] += rtl in {"1", "true", "on"}
    counts["explicit_ltr"] += rtl in {"0", "false", "off"}
    counts["direction_not_explicit"] += rtl is None
    counts["explicit_left_alignment"] += align in {"left", "l"}
    counts["alignment_not_explicit"] += align is None
    counts["explicit_justified_alignment"] += align in {"both", "justify", "just"}
    for i, (r, t) in enumerate(runs):
        kind = script(t)
        langs = lang(r)
        if kind == "arabic-script":
            chosen = langs[0] or langs[1] if fmt == "word" else langs[1]
            counts["arabic_script_runs_explicit_fa"] += bool(chosen and chosen.lower().startswith("fa"))
            counts["arabic_script_runs_explicit_other"] += bool(chosen and not chosen.lower().startswith("fa"))
            counts["arabic_script_runs_language_not_explicit"] += not chosen
        elif t and set(t) <= NEUTRALS:
            # Interior neutral-only run between Arabic-script runs: candidate, never a forced edit.
            if 0 < i < len(runs) - 1 and all(script(runs[j][1]) == "arabic-script" for j in (i-1, i+1)):
                counts["interior_neutral_runs_for_review"] += 1
                chosen = (langs[0] or langs[1]) if fmt == "word" else langs[1]
                counts["interior_neutral_runs_explicit_non_fa"] += bool(chosen and not chosen.lower().startswith("fa"))
                counts["interior_neutral_runs_language_not_explicit"] += not chosen


def read_xml(zf, entry):
    if entry.file_size > MAX_PART:
        raise ValueError("XML part exceeds size limit")
    with zf.open(entry) as stream:
        raw = stream.read(MAX_PART + 1)
    if len(raw) > MAX_PART:
        raise ValueError("XML part exceeds size limit")
    # Removing NULs catches UTF-16/32 declarations as well as ASCII-compatible XML.
    if re.search(br"<!\s*(?:DOCTYPE|ENTITY)\b", raw.replace(b"\x00", b""), re.I):
        raise ValueError("DTD/entity declaration rejected")
    return ET.fromstring(raw)


def audit(path):
    path = Path(path)
    ext = path.suffix.lower()
    report = {"format": ext, "mode": "read-only", "parts": {},
              "limitations": ["Arabic-script detection is not Persian language identification.",
                              "Counts are review candidates, not confirmed defects.",
                              "Explicit properties only; inheritance, font shaping and visual layout are unverified.",
                              "No source contents are emitted; no edits or rendering performed."]}
    if ext in TEXT_EXT:
        with path.open("rb") as stream:
            data = stream.read(MAX_PART + 1)
        if len(data) > MAX_PART:
            raise ValueError("text exceeds size limit")
        counts = Counter()
        for line in data.decode("utf-8-sig").splitlines():
            lexical(line, counts)
        report["parts"]["text"] = dict(counts)
        report["limitations"].append("Raw lines including code, syntax and CSV fields; no language/RTL metadata inspection.")
        return report
    if ext not in ZIP_EXT:
        raise ValueError("unsupported format: use a native/editor or reliable text extraction workflow")
    with zipfile.ZipFile(path) as zf:
        entries = zf.infolist()
        if len(entries) > MAX_ENTRIES or sum(e.file_size for e in entries) > MAX_TOTAL:
            raise ValueError("archive exceeds audit limits")
        if len({e.filename for e in entries}) != len(entries):
            raise ValueError("duplicate archive member names")
        if any(e.flag_bits & 1 for e in entries):
            raise ValueError("encrypted archive members unsupported")
        for e in entries:
            name = e.filename
            fmt = None
            if ext in {".docx", ".docm"} and re.fullmatch(r"word/(?:document|header\d+|footer\d+|footnotes|endnotes|comments)\.xml", name):
                fmt = "word"
            elif ext in {".pptx", ".pptm"} and re.fullmatch(r"ppt/(?:slides/slide|notesSlides/notesSlide|slideLayouts/slideLayout|slideMasters/slideMaster|notesMasters/notesMaster)\d+\.xml", name):
                fmt = "slides"
            elif ext in {".xlsx", ".xlsm"} and re.fullmatch(r"xl/(?:sharedStrings|worksheets/sheet\d+)\.xml", name):
                fmt = "sheet"
            elif ext in {".odt", ".odp", ".ods"} and name in {"content.xml", "styles.xml"}:
                fmt = "odf"
            if fmt is None:
                continue
            root = read_xml(zf, e)
            counts = Counter()
            if fmt in {"word", "slides"}:
                for p in root.iter(W + "p" if fmt == "word" else A + "p"):
                    check_paragraph(p, counts, fmt)
            elif fmt == "sheet":
                for cell in root.iter(S + "si"):
                    lexical("".join(x.text or "" for x in cell.iter(S + "t")), counts)
                for cell in root.iter(S + "is"):
                    lexical("".join(x.text or "" for x in cell.iter(S + "t")), counts)
                for row in root.iter(S + "sheetView"):
                    counts["explicit_rtl_sheet_views"] += row.get("rightToLeft") in {"1", "true"}
                report["limitations"].append("Spreadsheet shared/inline strings and explicit sheet-view flags only; cell style, language, formula, chart and comment coverage unverified.")
            else:
                for p in root.iter():
                    if p.tag in {T + "p", T + "h"}:
                        lexical("".join(p.itertext()), counts)
                report["limitations"].append("ODF paragraph text only; styles, text:s spacing and locale metadata are not resolved.")
            report["parts"][name] = dict(counts)
    if not report["parts"]:
        raise ValueError("no recognized document parts")
    report["limitations"] = list(dict.fromkeys(report["limitations"] + [
        "Only listed XML parts are scanned; charts, SmartArt, embedded documents, images, custom part names and other stories may be omitted.",
        "Run-level checks do not resolve fields, nested paragraphs, revisions or inherited style properties."]))
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path, help="new JSON report; defaults to stdout")
    args = parser.parse_args()
    try:
        result = audit(args.input)
        if args.output:
            with args.output.open("x", encoding="utf-8") as stream:
                json.dump(result, stream, ensure_ascii=True, indent=2)
                stream.write("\n")
        else:
            print(json.dumps(result, ensure_ascii=True, indent=2))
    except (OSError, ValueError, RuntimeError, zipfile.BadZipFile, ET.ParseError) as exc:
        print(f"Audit refused or failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
