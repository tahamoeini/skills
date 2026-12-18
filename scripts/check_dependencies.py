#!/usr/bin/env python3
"""Check that standalone skill requirements match the collection dev constraints."""
import re
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINE = re.compile(r"^\s*([A-Za-z0-9_.-]+)\s*(.*?)\s*$")


def parse(path):
    requirements = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        clean = line.split("#", 1)[0].strip()
        if not clean:
            continue
        match = LINE.fullmatch(clean)
        if not match or clean.startswith(("-", ".", "/")):
            raise ValueError(f"{path.relative_to(root)}:{number}: use a plain package requirement")
        name, spec = match.groups()
        key = re.sub(r"[-_.]+", "-", name).casefold()
        if key in requirements:
            raise ValueError(f"{path.relative_to(root)}:{number}: duplicate dependency {name}")
        requirements[key] = (name, spec.replace(" ", ""))
    return requirements


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root",type=Path,default=ROOT)
    root=parser.parse_args().root.expanduser().resolve()
    root_file = root / "requirements-dev.txt"
    try:
        shared = parse(root_file)
        errors = []
        for path in sorted((root / "skills").glob("*/requirements.txt")):
            for key, (name, spec) in parse(path).items():
                if key not in shared:
                    errors.append(f"{path.relative_to(root)}: {name} is missing from requirements-dev.txt")
                elif shared[key][1] != spec:
                    errors.append(f"{path.relative_to(root)}: {name}{spec} conflicts with requirements-dev.txt ({shared[key][1]})")
        if errors:
            print("Dependency alignment errors:")
            print("\n".join(f" - {error}" for error in errors))
            return 1
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print("Dependency constraints are aligned across standalone packages and collection tooling.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
