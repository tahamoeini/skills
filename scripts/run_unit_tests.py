#!/usr/bin/env python3
"""Run each isolated suite; avoid collisions among independently installable packages."""
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
def main():
    suites=sorted((ROOT/"skills").glob("*/tests"))
    if (ROOT/"tests").is_dir():
        suites.append(ROOT/"tests")
    if not suites:
        return 1
    for suite in suites:
        print(f"Suite: {suite.relative_to(ROOT)}",flush=True)
        if subprocess.run([sys.executable,"-m","unittest","discover","-s",str(suite),"-v"],cwd=ROOT).returncode:
            return 1
    return 0
if __name__=="__main__":
    raise SystemExit(main())
