#!/usr/bin/env python3
"""Read-only structural and Persian/RTL quality audit for a DOCX package.

The report contains counts and metadata, not document excerpts, unless
--include-samples is explicitly requested.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

from lxml import etree

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": W_NS}
W = f"{{{W_NS}}}"
MAX_COMPRESSED_BYTES = 100 * 1024 * 1024
MAX_UNCOMPRESSED_BYTES = 500 * 1024 * 1024
MAX_ZIP_ENTRIES = 5000
MAX_XML_PART_BYTES = 80 * 1024 * 1024
STORY_RE = re.compile(
    r"^word/(?:document|header\d+|footer\d+|footnotes|endnotes|comments)\.xml$"
)

PERSIAN_SPECIFIC = set("پچژگکی")
PERSIAN_LANGUAGES = {"fa", "fa-ir"}
# Conservative signal only: Arabic quotations and mixed data are not automatically Persian.

ARABIC_SCRIPT_RE = re.compile(r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF]")
LATIN_RE = re.compile(r"[A-Za-z]")
DOUBLE_SPACE_RE = re.compile(r" {2,}")
SPACE_BEFORE_PUNCT_RE = re.compile(r"[ \u00A0\u202F]+[،؛؟,.!?:;]")
MISSING_SPACE_AFTER_PUNCT_RE = re.compile(r"(?<=[،؛؟,;:])(?=[^\s\d])")
MARKDOWN_RE = re.compile(r"(?:\*\*|^\s{0,3}#{1,6}\s|\[[^\]]+\]\([^)]+\))", re.MULTILINE)
PLACEHOLDER_RE = re.compile(
    r"(?i)(?:\[\s*untitled\s+(?:webpage|document)[^\]]*\]|"
    r"use code with caution|ai responses may include mistakes|"
    r"\bshow all\b|\btitle unavailable\b)"
)
BIDI_CONTROLS = {
    0x061C, 0x200E, 0x200F, 0x202A, 0x202B, 0x202C, 0x202D, 0x202E,
    0x2066, 0x2067, 0x2068, 0x2069,
}
DIACRITIC_RANGES = ((0x064B, 0x065F), (0x0670, 0x0670))


def _is_persian_language(value: str | None) -> bool:
    return bool(value and value.lower().replace("_", "-") in PERSIAN_LANGUAGES)


def _arabic_script_letters(text: str) -> int:
    return sum(ch.isalpha() and bool(ARABIC_SCRIPT_RE.fullmatch(ch)) for ch in text)


def _likely_persian(text: str) -> bool:
    return (_arabic_script_letters(text) > len(LATIN_RE.findall(text))
            and any(ch in PERSIAN_SPECIFIC for ch in text))


def _is_neutral_text(text: str) -> bool:
    # Digits, codes, formula symbols and other text are not punctuation-only.
    return bool(text) and all(ch.isspace() or ch in ".,،؛؟!?;:()[]{}«»" for ch in text)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _is_on(element: etree._Element | None) -> bool | None:
    if element is None:
        return None
    value = element.get(f"{W}val")
    if value is None:
        return True
    return value.lower() not in {"0", "false", "off", "no"}


def _nearest_paragraph_text(paragraph: etree._Element) -> str:
    parts: list[str] = []

    def walk(node: etree._Element) -> None:
        for child in node:
            if child is not paragraph and child.tag == W + "p":
                continue
            if child.tag == W + "t":
                parts.append(child.text or "")
            elif child.tag == W + "tab":
                parts.append("\t")
            elif child.tag in {W + "br", W + "cr"}:
                parts.append("\n")
            else:
                walk(child)

    walk(paragraph)
    return "".join(parts)


def _visible_run_text(run: etree._Element) -> str:
    return "".join(node.text or "" for node in run.iter(W + "t"))


def _load_xml(data: bytes, part_name: str) -> etree._Element:
    # Inspect the entire bounded XML part; declarations can occur beyond 4 KiB.
    if re.search(rb"<!DOCTYPE|<!ENTITY", data, flags=re.IGNORECASE):
        raise ValueError(f"Unsafe DTD/entity declaration in {part_name}")
    parser = etree.XMLParser(
        resolve_entities=False,
        no_network=True,
        load_dtd=False,
        huge_tree=False,
        recover=False,
        remove_comments=False,
    )
    root = etree.fromstring(data, parser=parser)
    # Parsed metadata covers UTF-16 and DTD declarations beyond the preamble.
    if root.getroottree().docinfo.doctype:
        raise ValueError(f"Unsafe DTD/entity declaration in {part_name}")
    return root


def _sample(text: str, limit: int = 120) -> str:
    compact = re.sub(r"\s+", " ", text).strip()
    if len(compact) > limit:
        return compact[: limit - 1] + "…"
    return compact


def audit_docx(path: Path, include_samples: bool = False, max_samples: int = 5) -> dict[str, Any]:
    path = path.expanduser().resolve()
    if not path.is_file():
        raise FileNotFoundError(f"Input file does not exist: {path}")
    if path.suffix.lower() != ".docx":
        raise ValueError("Only .docx files are supported. Convert other formats explicitly first.")
    size = path.stat().st_size
    if size > MAX_COMPRESSED_BYTES:
        raise ValueError("Input exceeds the 100 MiB compressed-file safety limit.")

    with zipfile.ZipFile(path, "r") as archive:
        infos = archive.infolist()
        if len(infos) > MAX_ZIP_ENTRIES:
            raise ValueError("DOCX archive contains more than 5,000 entries.")
        names = [item.filename for item in infos]
        if len(names) != len(set(names)):
            raise ValueError("DOCX archive contains duplicate member names.")
        if sum(item.file_size for item in infos) > MAX_UNCOMPRESSED_BYTES:
            raise ValueError("DOCX uncompressed content exceeds the 500 MiB safety limit.")
        if any(item.flag_bits & 0x1 for item in infos):
            raise ValueError("Encrypted ZIP members are not supported.")
        corrupt = archive.testzip()
        if corrupt:
            raise ValueError(f"Corrupt ZIP member: {corrupt}")
        if "word/document.xml" not in names:
            raise ValueError("The package does not contain word/document.xml.")

        story_names = sorted(name for name in names if STORY_RE.match(name))
        parsed: dict[str, etree._Element] = {}
        for name in story_names:
            info = archive.getinfo(name)
            if info.file_size > MAX_XML_PART_BYTES:
                raise ValueError(f"XML part exceeds the 80 MiB limit: {name}")
            parsed[name] = _load_xml(archive.read(name), name)

        styles_root = None
        if "word/styles.xml" in names:
            styles_info = archive.getinfo("word/styles.xml")
            if styles_info.file_size > MAX_XML_PART_BYTES:
                raise ValueError("word/styles.xml exceeds the 80 MiB limit.")
            styles_root = _load_xml(archive.read("word/styles.xml"), "word/styles.xml")

        settings_root = None
        if "word/settings.xml" in names:
            settings_info = archive.getinfo("word/settings.xml")
            if settings_info.file_size > MAX_XML_PART_BYTES:
                raise ValueError("word/settings.xml exceeds the 80 MiB limit.")
            settings_root = _load_xml(archive.read("word/settings.xml"), "word/settings.xml")

    style_names: dict[str, str] = {}
    if styles_root is not None:
        for style in styles_root.xpath(".//w:style", namespaces=NS):
            style_id = style.get(W + "styleId")
            name_el = style.find("w:name", NS)
            display_name = name_el.get(W + "val") if name_el is not None else style_id
            if style_id:
                style_names[style_id] = display_name or style_id

    # Resolve supported direct, paragraph/character style and document-default
    # formatting before calling a property absent. Word may also use numbering
    # or theme-driven behavior; unresolved values remain explicitly unknown.
    styles_by_id: dict[str, etree._Element] = {}
    if styles_root is not None:
        styles_by_id = {
            el.get(W + "styleId"): el
            for el in styles_root.xpath(".//w:style", namespaces=NS)
            if el.get(W + "styleId")
        }
    default_paragraph_style_id = next((
        sid for sid, style in styles_by_id.items()
        if style.get(W + "type") == "paragraph" and
        style.get(W + "default", "").lower() in {"1", "true", "on"}
    ), None)
    default_ppr = styles_root.find("w:docDefaults/w:pPrDefault/w:pPr", NS) if styles_root is not None else None
    default_rpr = styles_root.find("w:docDefaults/w:rPrDefault/w:rPr", NS) if styles_root is not None else None

    def style_chain(style_id: str | None):
        seen: set[str] = set()
        while style_id and style_id not in seen:
            seen.add(style_id)
            style = styles_by_id.get(style_id)
            if style is None:
                return
            yield style
            parent = style.find("w:basedOn", NS)
            style_id = parent.get(W + "val") if parent is not None else None

    def property_from(candidates: list[etree._Element | None],
                      tag: str, attribute: str | None = None) -> str | bool | None:
        for parent in candidates:
            if parent is None:
                continue
            child = parent.find("w:" + tag, NS)
            if child is None:
                continue
            if attribute is not None:
                value = child.get(W + attribute)
                if value is not None:
                    return value
            else:
                return _is_on(child)
        return None

    metrics: Counter[str] = Counter()
    paragraph_styles: Counter[str] = Counter()
    paragraph_alignments: Counter[str] = Counter()
    paragraph_directions: Counter[str] = Counter()
    run_languages: Counter[str] = Counter()
    run_directions: Counter[str] = Counter()
    table_directions: Counter[str] = Counter()
    section_directions: Counter[str] = Counter()
    run_fonts: Counter[str] = Counter()
    finding_counts: Counter[str] = Counter()
    finding_meta: dict[str, tuple[str, str]] = {}
    finding_samples: dict[str, list[dict[str, str]]] = defaultdict(list)

    def flag(code: str, count: int, severity: str, description: str, part: str, text: str) -> None:
        if count <= 0:
            return
        finding_counts[code] += count
        finding_meta[code] = (severity, description)
        if include_samples and len(finding_samples[code]) < max_samples:
            finding_samples[code].append({"part": part, "excerpt": _sample(text)})

    for part_name, root in parsed.items():
        paragraphs = root.xpath(".//w:p", namespaces=NS)
        tables = root.xpath(".//w:tbl", namespaces=NS)
        metrics[f"paragraphs:{part_name}"] += len(paragraphs)
        metrics[f"tables:{part_name}"] += len(tables)
        metrics[f"rows:{part_name}"] += len(root.xpath(".//w:tr", namespaces=NS))
        metrics[f"cells:{part_name}"] += len(root.xpath(".//w:tc", namespaces=NS))
        metrics[f"runs:{part_name}"] += len(root.xpath(".//w:r", namespaces=NS))
        metrics[f"hyperlinks:{part_name}"] += len(root.xpath(".//w:hyperlink", namespaces=NS))
        metrics[f"field_chars:{part_name}"] += len(root.xpath(".//w:fldChar", namespaces=NS))
        metrics[f"field_instructions:{part_name}"] += len(root.xpath(".//w:instrText", namespaces=NS))
        metrics[f"tracked_insertions:{part_name}"] += len(root.xpath(".//w:ins", namespaces=NS))
        metrics[f"tracked_deletions:{part_name}"] += len(root.xpath(".//w:del", namespaces=NS))
        metrics[f"comment_anchors:{part_name}"] += len(root.xpath(".//w:commentRangeStart", namespaces=NS))
        metrics[f"content_controls:{part_name}"] += len(root.xpath(".//w:sdt", namespaces=NS))
        metrics[f"textboxes:{part_name}"] += len(root.xpath(".//w:txbxContent", namespaces=NS))
        metrics[f"drawings:{part_name}"] += len(root.xpath(".//w:drawing", namespaces=NS))

        for table in tables:
            bidi_visual = table.find("w:tblPr/w:bidiVisual", NS)
            if bidi_visual is None:
                direction = "unspecified"
            else:
                direction = "rtl_visual" if _is_on(bidi_visual) else "ltr_visual_explicit"
            table_directions[direction] += 1

        for paragraph in paragraphs:
            text = _nearest_paragraph_text(paragraph)
            if not text.strip():
                metrics["empty_paragraphs"] += 1
                continue
            metrics["nonempty_paragraphs"] += 1
            metrics["characters"] += len(text)
            metrics["persian_specific_characters"] += sum(ch in PERSIAN_SPECIFIC for ch in text)
            metrics["arabic_script_characters"] += len(ARABIC_SCRIPT_RE.findall(text))
            metrics["latin_letters"] += len(LATIN_RE.findall(text))
            metrics["persian_digits"] += sum("\u06F0" <= ch <= "\u06F9" for ch in text)
            metrics["arabic_indic_digits"] += sum("\u0660" <= ch <= "\u0669" for ch in text)
            metrics["latin_digits"] += sum("0" <= ch <= "9" for ch in text)
            metrics["zwnj_u200c"] += text.count("\u200c")
            metrics["zwj_u200d"] += text.count("\u200d")
            metrics["zero_width_space_u200b"] += text.count("\u200b")
            metrics["nbsp_u00a0"] += text.count("\u00a0")
            metrics["narrow_nbsp_u202f"] += text.count("\u202f")
            metrics["tatweel_u0640"] += text.count("\u0640")
            metrics["diacritics"] += sum(any(a <= ord(ch) <= b for a, b in DIACRITIC_RANGES) for ch in text)
            metrics["bidi_control_characters"] += sum(ord(ch) in BIDI_CONTROLS for ch in text)
            metrics["manual_line_breaks"] += text.count("\n")

            arabic_count = len(ARABIC_SCRIPT_RE.findall(text))
            latin_count = len(LATIN_RE.findall(text))
            if arabic_count and latin_count:
                metrics["mixed_script_paragraphs"] += 1
                flag("MIXED_SCRIPT_PARAGRAPH", 1, "info",
                     "The paragraph contains both Arabic-script and Latin letters; this is common in Persian documents but may need run-level review for punctuation and direction.", part_name, text)
            if arabic_count > latin_count:
                metrics["arabic_dominant_paragraphs"] += 1

            ppr = paragraph.find("w:pPr", NS)
            style_el = ppr.find("w:pStyle", NS) if ppr is not None else None
            style_id = ((style_el.get(W + "val") if style_el is not None else None)
                        or default_paragraph_style_id or "(direct/default)")
            style_ppr = [sty.find("w:pPr", NS) for sty in style_chain(style_id)]
            style_rpr = [sty.find("w:rPr", NS) for sty in style_chain(style_id)]
            paragraph_properties = [ppr, *style_ppr, default_ppr]
            bidi_value = property_from(paragraph_properties, "bidi")
            jc_value = property_from(paragraph_properties, "jc", "val")
            paragraph_directions["rtl" if bidi_value is True else "ltr_explicit" if bidi_value is False else "unspecified"] += 1
            paragraph_alignments[jc_value if isinstance(jc_value, str) else "unspecified"] += 1
            likely_persian = _likely_persian(text)
            if likely_persian:
                metrics["likely_persian_paragraphs"] += 1
                if bidi_value is False:
                    flag("PERSIAN_PARAGRAPH_EXPLICIT_LTR", 1, "warning",
                         "Likely Persian paragraph has effective LTR direction (direct/style/default).",
                         part_name, text)
                elif bidi_value is None:
                    flag("PERSIAN_PARAGRAPH_DIRECTION_UNRESOLVED", 1, "review",
                         "No RTL property resolved from direct formatting, style chain or document defaults; inspect Word.",
                         part_name, text)
                if jc_value == "left":
                    flag("PERSIAN_PARAGRAPH_LEFT_ALIGNED", 1, "warning",
                         "Likely Persian paragraph resolves to left alignment; use justified by default or right/center when appropriate.",
                         part_name, text)
                elif jc_value is None:
                    flag("PERSIAN_PARAGRAPH_ALIGNMENT_UNRESOLVED", 1, "review",
                         "Paragraph alignment is unresolved; confirm RTL-appropriate alignment in Word.",
                         part_name, text)
            paragraph_styles[style_names.get(style_id, style_id)] += 1
            if style_id and (style_id.lower().startswith("heading") or "title" in style_id.lower()):
                metrics["styled_heading_paragraphs"] += 1

            flag("ARABIC_YEH_U064A", text.count("\u064a"), "review",
                 "Arabic yeh (U+064A) occurs in text; determine whether it belongs to Arabic quotations or Persian prose before conversion.", part_name, text)
            flag("ARABIC_KAF_U0643", text.count("\u0643"), "review",
                 "Arabic kaf (U+0643) occurs in text; determine whether it belongs to Arabic quotations or Persian prose before conversion.", part_name, text)
            flag("DOUBLE_ASCII_SPACES", len(DOUBLE_SPACE_RE.findall(text)), "warning",
                 "Repeated ASCII spaces may be accidental; inspect alignment and intentional spacing before collapsing.", part_name, text)
            flag("SPACE_BEFORE_PUNCTUATION", len(SPACE_BEFORE_PUNCT_RE.findall(text)), "warning",
                 "Whitespace appears immediately before punctuation; review language-specific and numeric contexts.", part_name, text)
            flag("MISSING_SPACE_AFTER_PUNCTUATION", len(MISSING_SPACE_AFTER_PUNCT_RE.findall(text)), "review",
                 "Punctuation may be followed by text without a separating space; URLs, abbreviations, and numeric forms can be false positives.", part_name, text)
            flag("ZERO_WIDTH_SPACE_U200B", text.count("\u200b"), "review",
                 "Zero-width space (U+200B) is present; distinguish it from the Persian ZWNJ (U+200C) before changing it.", part_name, text)
            flag("BIDI_CONTROL_CHARACTERS", sum(ord(ch) in BIDI_CONTROLS for ch in text), "review",
                 "Unicode bidirectional control characters are present; inspect their purpose and pairing before removal.", part_name, text)
            flag("TATWEEL_U0640", text.count("\u0640"), "review",
                 "Arabic tatweel is present; remove only if it is not intentional quoted or typographic content.", part_name, text)
            diacritic_count = sum(any(a <= ord(ch) <= b for a, b in DIACRITIC_RANGES) for ch in text)
            flag("ARABIC_DIACRITICS", diacritic_count, "info",
                 "Arabic combining marks are present; preserve them in quotations, religious text, names, and linguistic material.", part_name, text)
            flag("MARKDOWN_ARTIFACTS", len(MARKDOWN_RE.findall(text)), "review",
                 "Markdown-like markers remain in the paragraph; confirm whether they are literal content or unconverted formatting.", part_name, text)
            flag("AI_PLACEHOLDER_ARTIFACTS", len(PLACEHOLDER_RE.findall(text)), "warning",
                 "A common search/AI placeholder appears in the document; verify and remove only if it is not intended content.", part_name, text)

            visible_runs = []
            for run in paragraph.xpath(".//w:r", namespaces=NS):
                nearest = run.xpath("ancestor::w:p[1]", namespaces=NS)
                if nearest and nearest[0] is paragraph:
                    run_text = _visible_run_text(run)
                    if run_text:
                        visible_runs.append((run, run_text))
            for index, (run, run_text) in enumerate(visible_runs):
                rpr = run.find("w:rPr", NS)
                lang_el = rpr.find("w:lang", NS) if rpr is not None else None
                run_style_el = rpr.find("w:rStyle", NS) if rpr is not None else None
                run_style_id = run_style_el.get(W + "val") if run_style_el is not None else None
                run_properties = [rpr, *[sty.find("w:rPr", NS) for sty in style_chain(run_style_id)],
                                  *style_rpr, default_rpr]
                effective_lang = property_from(run_properties, "lang", "val")
                effective_bidi_lang = property_from(run_properties, "lang", "bidi")
                if likely_persian:
                    has_arabic_script = bool(_arabic_script_letters(run_text))
                    # Explicit Arabic language on a run with no Persian-specific letters is
                    # a plausible quotation; do not diagnose its language as wrong.
                    explicit_arabic = any(isinstance(value, str) and
                                          value.lower().replace("_", "-").split("-")[0] == "ar"
                                          for value in (effective_bidi_lang, effective_lang))
                    candidate_letters = has_arabic_script and not (
                        explicit_arabic and not any(ch in PERSIAN_SPECIFIC for ch in run_text))
                    neighbors = (visible_runs[j][1] for j in (index - 1, index + 1)
                                 if 0 <= j < len(visible_runs))
                    neutral_only = _is_neutral_text(run_text) and any(
                        _arabic_script_letters(t) and not LATIN_RE.search(t) for t in neighbors)
                    wrong_bidi = isinstance(effective_bidi_lang, str) and not _is_persian_language(effective_bidi_lang)
                    english_only = (isinstance(effective_lang, str)
                                    and not _is_persian_language(effective_lang)
                                    and not _is_persian_language(effective_bidi_lang))
                    if candidate_letters and (wrong_bidi or english_only):
                        flag("PERSIAN_RUN_LANGUAGE_CONFLICT", 1,
                             "warning" if _likely_persian(run_text) else "review",
                             "Arabic-script run in likely Persian context resolves to a non-Persian proofing language; inspect inherited w:lang and Arabic quotation exceptions.",
                             part_name, run_text)
                    elif neutral_only and (wrong_bidi or
                                           (isinstance(effective_lang, str) and
                                            not _is_persian_language(effective_lang))):
                        flag("PERSIAN_NEUTRAL_RUN_LANGUAGE_CONFLICT", 1, "review",
                             "Punctuation/space-only run has non-Persian Latin/default or bidi language. Word may classify neutral characters differently; inspect selected characters and surrounding English/Arabic content.",
                             part_name, run_text)
                    elif (candidate_letters or neutral_only) and effective_bidi_lang is None and effective_lang is None:
                        flag("PERSIAN_RUN_LANGUAGE_UNRESOLVED", 1, "review",
                             "No proofing language resolved for Persian/neutral run. Verify Word language selection, including spaces and punctuation.",
                             part_name, run_text)
                    if candidate_letters:
                        cs_font = property_from(run_properties, "rFonts", "cs")
                        cs_theme = property_from(run_properties, "rFonts", "cstheme")
                        latin_font = property_from(run_properties, "rFonts", "ascii")
                        if latin_font and not cs_font and not cs_theme:
                            flag("PERSIAN_COMPLEX_SCRIPT_FONT_UNRESOLVED", 1, "review",
                                 "Latin font is set but no complex-script font slot was resolved. Word may fall back to another font; verify intended font in Word.",
                                 part_name, run_text)
                if lang_el is not None:
                    for attr in ("val", "bidi", "eastAsia"):
                        value = lang_el.get(W + attr)
                        if value:
                            run_languages[f"{attr}:{value}"] += 1
                fonts_el = rpr.find("w:rFonts", NS) if rpr is not None else None
                if fonts_el is not None:
                    for attr in ("ascii", "hAnsi", "cs", "eastAsia"):
                        value = fonts_el.get(W + attr)
                        if value:
                            run_fonts[f"{attr}:{value}"] += 1
                rtl_el = rpr.find("w:rtl", NS) if rpr is not None else None
                rtl_value = _is_on(rtl_el)
                run_directions["rtl_explicit" if rtl_value is True else "ltr_explicit" if rtl_value is False else "unspecified"] += 1

    metrics["story_part_count"] = len(parsed)
    metrics["section_properties"] = sum(
        len(root.xpath(".//w:sectPr", namespaces=NS)) for root in parsed.values()
    )
    for root in parsed.values():
        for section in root.xpath(".//w:sectPr", namespaces=NS):
            bidi = section.find("w:bidi", NS)
            value = _is_on(bidi)
            section_directions["rtl" if value is True else "ltr_explicit" if value is False else "unspecified"] += 1
    metrics["tables_total"] = sum(v for k, v in metrics.items() if k.startswith("tables:"))
    metrics["rows_total"] = sum(v for k, v in metrics.items() if k.startswith("rows:"))
    metrics["cells_total"] = sum(v for k, v in metrics.items() if k.startswith("cells:"))
    metrics["runs_total"] = sum(v for k, v in metrics.items() if k.startswith("runs:"))
    metrics["paragraphs_total"] = sum(v for k, v in metrics.items() if k.startswith("paragraphs:"))
    metrics["tracked_insertions"] = sum(v for k, v in metrics.items() if k.startswith("tracked_insertions:"))
    metrics["tracked_deletions"] = sum(v for k, v in metrics.items() if k.startswith("tracked_deletions:"))
    metrics["hyperlinks"] = sum(v for k, v in metrics.items() if k.startswith("hyperlinks:"))
    metrics["field_chars"] = sum(v for k, v in metrics.items() if k.startswith("field_chars:"))
    metrics["field_instructions"] = sum(v for k, v in metrics.items() if k.startswith("field_instructions:"))
    metrics["comments_anchors"] = sum(v for k, v in metrics.items() if k.startswith("comment_anchors:"))
    metrics["content_controls"] = sum(v for k, v in metrics.items() if k.startswith("content_controls:"))
    metrics["textboxes"] = sum(v for k, v in metrics.items() if k.startswith("textboxes:"))
    metrics["drawings"] = sum(v for k, v in metrics.items() if k.startswith("drawings:"))

    findings = []
    for code, count in sorted(finding_counts.items()):
        severity, description = finding_meta[code]
        item: dict[str, Any] = {"code": code, "severity": severity, "count": count, "description": description}
        if include_samples:
            item["samples"] = finding_samples.get(code, [])
        findings.append(item)

    return {
        "tool": "persian-document-formatter-qa/docx_audit.py",
        "tool_version": "0.2.0",
        "file": path.name,
        "file_size_bytes": size,
        "sha256": _sha256(path),
        "package": {
            "story_parts": list(parsed.keys()),
            "styles_part_present": styles_root is not None,
            "settings_part_present": settings_root is not None,
            "signed_package": any(name.startswith("_xmlsignatures/") for name in names),
        },
        "metrics": dict(sorted(metrics.items())),
        "paragraph_styles_top_30": paragraph_styles.most_common(30),
        "paragraph_alignments": dict(paragraph_alignments),
        "paragraph_directions": dict(paragraph_directions),
        "run_languages": dict(run_languages),
        "run_fonts": dict(run_fonts),
        "run_directions": dict(run_directions),
        "table_directions": dict(table_directions),
        "section_directions": dict(section_directions),
        "findings": findings,
        "limitations": [
            "Read-only structural audit; it does not edit the document.",
            "Counts are based on WordprocessingML story parts found in the package; embedded OLE objects and some drawing text may require separate extraction.",
            "Direction, language, punctuation, and numeral findings are diagnostic signals, not proof of an error.",
            "Effective properties are resolved from direct formatting, explicit/default paragraph styles, linked style chains and document defaults where available; table/numbering styles, themes and target Word rendering may differ.",
            "Likely Persian classification is conservative and may miss short Persian text; Arabic quotations are not automatically classified as Persian; other Arabic-script languages can appear similar. Neutral candidates require adjacent Arabic-script text; numeric-only tokens are excluded.",
            "Pagination, font substitution, visual punctuation order, and rendered layout require opening or rendering the file in the target word processor.",
            "The script does not validate factual claims, source metadata, APA compliance, or citation truth.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docx", type=Path, help="Input .docx file (read-only)")
    parser.add_argument("--output", type=Path, help="Write JSON report to this path; default is stdout")
    parser.add_argument("--include-samples", action="store_true", help="Include short text excerpts in the report (privacy-sensitive)")
    parser.add_argument("--max-samples", type=int, default=5, help="Maximum excerpts per finding code (default: 5)")
    args = parser.parse_args()
    if args.max_samples < 0 or args.max_samples > 20:
        parser.error("--max-samples must be between 0 and 20")
    try:
        report = audit_docx(args.docx, include_samples=args.include_samples, max_samples=args.max_samples)
        rendered = json.dumps(report, ensure_ascii=False, indent=2)
        if args.output:
            output = args.output.expanduser().absolute()
            if output.resolve() == args.docx.expanduser().resolve():
                raise ValueError("Report output must not overwrite the source DOCX.")
            output.parent.mkdir(parents=True, exist_ok=True)
            with output.open("x", encoding="utf-8") as handle:
                handle.write(rendered + "\n")
        else:
            print(rendered)
        return 0
    except Exception as exc:  # CLI boundary: report actionable failure without a traceback by default.
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
