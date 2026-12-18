#!/usr/bin/env python3
"""Paragraph-level comparison for UTF-8 text and Markdown files.

This is a baseline text comparator, not a DOCX/PDF layout or semantic-diff engine.
"""
import argparse, difflib, json, re, sys, unicodedata
from pathlib import Path
from collections import defaultdict

def paragraphs(text):
    parts = re.split(r"\n\s*\n", text.strip()) if text.strip() else []
    return [p for p in parts if p.strip()]

def norm(value):
    value = unicodedata.normalize("NFC", value)
    return re.sub(r"\s+", " ", value).strip()

def compare(old, new):
    sm = difflib.SequenceMatcher(a=[norm(x) for x in old], b=[norm(x) for x in new], autojunk=False)
    deleted, added, changed = [], [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "delete":
            deleted.extend({"old_index": i + 1, "text": old[i]} for i in range(i1, i2))
        elif tag == "insert":
            added.extend({"new_index": j + 1, "text": new[j]} for j in range(j1, j2))
        elif tag == "replace":
            changed.append({
                "old_range": [i1 + 1, i2], "new_range": [j1 + 1, j2],
                "before": old[i1:i2], "after": new[j1:j2]
            })
    # Reclassify unique exact paragraph matches across delete/insert sets as moves.
    old_map, new_map = defaultdict(list), defaultdict(list)
    for item in deleted: old_map[norm(item["text"])].append(item)
    for item in added: new_map[norm(item["text"])].append(item)
    moved, still_deleted, still_added = [], [], []
    used_new = set()
    for item in deleted:
        key = norm(item["text"])
        candidates = new_map.get(key, [])
        if len(old_map[key]) == 1 and len(candidates) == 1 and id(candidates[0]) not in used_new:
            target = candidates[0]
            moved.append({"from_index": item["old_index"], "to_index": target["new_index"], "text": item["text"]})
            used_new.add(id(target))
        else:
            still_deleted.append(item)
    for item in added:
        if id(item) not in used_new:
            still_added.append(item)
    return {
        "summary": {
            "original_paragraphs": len(old), "revised_paragraphs": len(new),
            "added": len(still_added), "deleted": len(still_deleted),
            "changed_blocks": len(changed), "moved": len(moved)
        },
        "added": still_added, "deleted": still_deleted, "changed_blocks": changed, "moved": moved,
        "method": "SequenceMatcher paragraph alignment with conservative unique exact-move detection; whitespace collapsed and Unicode NFC used for matching only. Moves within replace blocks may remain changed blocks; repeated paragraphs are ambiguous."
    }

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("original", type=Path)
    p.add_argument("revised", type=Path)
    p.add_argument("--format", choices=("json", "diff"), default="json")
    p.add_argument("--output", type=Path)
    args = p.parse_args()
    try:
        original_text, revised_text = (p.read_text(encoding="utf-8-sig") for p in (args.original, args.revised))
        old, new = paragraphs(original_text), paragraphs(revised_text)
    except Exception as exc:
        print(f"ERROR: unable to read inputs as UTF-8 text: {exc}", file=sys.stderr)
        return 2
    result = compare(old, new)
    if args.format == "json":
        output = json.dumps(result, ensure_ascii=False, indent=2)
    else:
        output = "".join(difflib.unified_diff(
            original_text.splitlines(True),
            revised_text.splitlines(True),
            fromfile=str(args.original), tofile=str(args.revised)
        ))
    if args.output:
        if args.output.resolve() in (args.original.resolve(), args.revised.resolve()):
            p.error("output must not overwrite input")
        with args.output.open("x", encoding="utf-8") as out:
            out.write(output)
    else:
        print(output)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
