#!/usr/bin/env python3
"""Read-only inventory of a DOCX file: paragraphs, tables, headings, words, and SHA-256."""
import argparse, hashlib, json, re, sys, zipfile
from pathlib import Path
import xml.etree.ElementTree as ET
from xml.parsers.expat import ParserCreate

NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
MAX_FILE = 100 * 1024 * 1024
MAX_TOTAL_UNCOMPRESSED = 500 * 1024 * 1024

def inventory(path):
    if path.stat().st_size > MAX_FILE:
        raise ValueError("File exceeds the 100 MB safety limit.")
    with zipfile.ZipFile(path) as z:
        infos = z.infolist()
        if len(infos) > 5000:
            raise ValueError("DOCX archive contains an unusually large number of entries.")
        total = sum(i.file_size for i in infos)
        if total > MAX_TOTAL_UNCOMPRESSED:
            raise ValueError("Uncompressed archive exceeds the 500 MB safety limit.")
        bad = z.testzip()
        if bad:
            raise ValueError(f"Corrupt archive member: {bad}")
        xml = z.read("word/document.xml")
    # Expat rejects DTDs/entities before ElementTree sees document content,
    # including UTF-16 encodings that a byte substring search can miss.
    parser = ParserCreate()
    def reject(*_args):
        raise ValueError("Unsafe DTD/entity declaration")
    parser.StartDoctypeDeclHandler = reject
    parser.EntityDeclHandler = reject
    parser.ExternalEntityRefHandler = reject
    parser.Parse(xml, True)
    root = ET.fromstring(xml)
    body = root.find(".//w:body", NS)
    paragraphs, headings, tables = [], [], 0
    if body is not None:
        for child in body.iter():
            tag = child.tag.rsplit("}", 1)[-1]
            if tag == "p":
                text = "".join(t.text or "" for t in child.findall(".//w:t", NS))
                style_el = child.find("./w:pPr/w:pStyle", NS)
                style = style_el.attrib.get(f"{{{NS['w']}}}val") if style_el is not None else None
                if text.strip():
                    paragraphs.append({"text": text, "style": style})
                    if style and (style.lower().startswith("heading") or "title" in style.lower()):
                        headings.append({"style": style, "text": text})
            elif tag == "tbl":
                tables += 1
    text_all = "\n".join(p["text"] for p in paragraphs)
    words = re.findall(r"\w+(?:\u200c\w+)*", text_all, flags=re.UNICODE)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    return {
        "file": path.name, "sha256": digest, "paragraph_count": len(paragraphs),
        "heading_count": len(headings), "headings": headings, "table_count": tables,
        "word_count_approx": len(words),
        "note": "Read-only main-body inventory, including table/control paragraphs and nested tables. Approximate word count preserves ZWNJ within words; headings may contain text. Pagination, visual layout, headers/footers, and embedded objects require separate inspection."
    }

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("docx", type=Path)
    p.add_argument("--output", type=Path)
    args = p.parse_args()
    try:
        result = inventory(args.docx)
        output = json.dumps(result, ensure_ascii=False, indent=2)
        if args.output:
            if args.output.resolve() == args.docx.resolve(): raise ValueError("Output must not overwrite input")
            with args.output.open("x", encoding="utf-8") as out: out.write(output)
        else: print(output)
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
