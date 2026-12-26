#!/usr/bin/env python3
"""Report explicit bidirectional formatting controls in UTF-8 repository text.

Persian ZWNJ (U+200C) and ZWJ (U+200D) are intentionally allowed.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import unicodedata

BIDI_CONTROLS = {
    0x061C,  # Arabic Letter Mark
    0x200E, 0x200F,  # LRM, RLM
    0x202A, 0x202B, 0x202C, 0x202D, 0x202E,  # embeddings and overrides
    0x2066, 0x2067, 0x2068, 0x2069,  # isolates
}
SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", "node_modules", "dist", "build"}


def scan_text(text: str) -> list[tuple[int, int, int, str]]:
    findings = []
    for line_no, line in enumerate(text.splitlines(), 1):
        for column, char in enumerate(line, 1):
            codepoint = ord(char)
            if codepoint in BIDI_CONTROLS:
                findings.append((line_no, column, codepoint, unicodedata.name(char, "UNKNOWN")))
    return findings


def iter_text_files(root: Path):
    for path in root.rglob("*"):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        try:
            raw = path.read_bytes()
        except OSError:
            continue
        if b"\0" in raw:
            continue
        try:
            yield path, raw.decode("utf-8-sig")
        except UnicodeDecodeError:
            continue


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--fail-on-findings", action="store_true", help="return nonzero when a bidi control is found")
    args = parser.parse_args()
    root = args.root.resolve()
    count = 0
    for path, text in iter_text_files(root):
        for line, column, codepoint, name in scan_text(text):
            count += 1
            print(f"{path.relative_to(root)}:{line}:{column}: U+{codepoint:04X} {name}")
    print(f"Bidirectional formatting controls: {count}; ZWNJ U+200C and ZWJ U+200D are allowed.")
    return 1 if count and args.fail_on_findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
