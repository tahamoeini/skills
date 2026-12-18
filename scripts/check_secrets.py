#!/usr/bin/env python3
"""Detect a limited set of high-signal credential patterns; never print matched values."""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]
PATTERNS = [
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----"),
    re.compile(r"\b(?:ghp_|github_pat_|gho_|ghu_|ghs_|ghr_)[A-Za-z0-9_]{30,}\b"),
    re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"),
    re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{35,}\b"),
]
def main():
    count=0
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path.is_symlink() or any(p in {".git","__pycache__",".venv"} for p in path.relative_to(ROOT).parts):
            continue
        if path.resolve()==Path(__file__).resolve(): continue
        try: lines=path.read_text(encoding="utf-8").splitlines()
        except (UnicodeError,OSError): continue
        for line_no,line in enumerate(lines,1):
            if any(pattern.search(line) for pattern in PATTERNS):
                print(f"Potential secret: {path.relative_to(ROOT)}:{line_no}")
                count+=1
    print(f"High-signal matches: {count}; this is not a comprehensive secret scan.")
    return int(bool(count))
if __name__=="__main__":
    raise SystemExit(main())
