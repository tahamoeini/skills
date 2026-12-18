#!/usr/bin/env python3
"""Read-only validation of relative file move plans. Cycles require staged execution."""
import argparse
import json
import sys
from pathlib import Path


def checked_path(root, value):
    if not isinstance(value, str) or not value.strip() or "\\" in value or ":" in value:
        raise ValueError("use nonempty portable relative paths with '/' separators")
    rel = Path(value)
    if rel.is_absolute() or ".." in rel.parts or not rel.parts:
        raise ValueError("paths must be relative and cannot contain '..'")
    path = root
    for part in rel.parts:
        if part.startswith(".move-stage-"):
            raise ValueError("reserved staging path")
        path = path / part
        if path.is_symlink():
            raise ValueError("symlink path is not allowed")
    if not path.resolve().is_relative_to(root):
        raise ValueError("path escapes authorized root")
    return path


def validate(root, payload, case_sensitive=False, allow_cycles=False):
    if not isinstance(payload, dict) or not isinstance(payload.get("moves"), list):
        raise ValueError("'moves' must be a list")
    moves, issues, sources, targets = [], [], set(), set()
    key = (lambda p: str(p)) if case_sensitive else (lambda p: str(p).casefold())
    for i, row in enumerate(payload["moves"], 1):
        try:
            src, dst = checked_path(root, row["src"]), checked_path(root, row["dst"])
            if not src.is_file():
                raise ValueError("source is not an existing regular file")
            if key(src) in sources or key(dst) in targets:
                raise ValueError("duplicate source or destination")
            if src == dst or (not case_sensitive and key(src) == key(dst)):
                raise ValueError("identical or case-only move; use a separately reviewed plan")
            sources.add(key(src))
            targets.add(key(dst))
            moves.append((src, dst))
        except (ValueError, KeyError, TypeError, OSError) as exc:
            issues.append(f"move {i}: {exc}")
    source_paths = {src for src, _ in moves}
    deps = {}
    for src, dst in moves:
        if dst in source_paths:
            deps[src] = dst
        elif dst.exists():
            issues.append(f"target already exists outside move set: {dst.relative_to(root)}")
        for parent in dst.parents:
            if parent == root:
                break
            if parent.exists() and not parent.is_dir():
                issues.append(f"target parent is a file: {dst.relative_to(root)}")
                break
    for src, dst in moves:
        if any(other != dst and other in dst.parents for _, other in moves):
            issues.append(f"target also used as directory: {dst.relative_to(root)}")
    checked = set()
    cycles = []
    for source in deps:
        chain, current = set(), source
        while current in deps and current not in checked:
            if current in chain:
                cycles.append(str(current.relative_to(root)))
                break
            chain.add(current)
            current = deps[current]
        checked.update(chain)
    if cycles and not allow_cycles:
        issues.extend(f"move cycle requires staging: {c}" for c in cycles)
    return moves, issues, cycles


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--plan", required=True, type=Path)
    parser.add_argument("--case-sensitive", action="store_true", help="Opt in only for a verified case-sensitive filesystem.")
    parser.add_argument("--allow-cycles", action="store_true", help="Preview cycles for the staged executor.")
    args = parser.parse_args()
    root = args.root.expanduser().resolve()
    try:
        if not root.is_dir():
            raise ValueError("root must be an existing directory")
        moves, issues, cycles = validate(root, json.loads(args.plan.read_text(encoding="utf-8")), args.case_sensitive, args.allow_cycles)
        print(json.dumps({"root": str(root), "move_count": len(moves), "moves": [{"src": a.relative_to(root).as_posix(), "dst": b.relative_to(root).as_posix()} for a,b in moves], "issues": issues, "cycles": cycles, "valid": not issues, "applied": False}, indent=2))
        return 1 if issues else 0
    except (ValueError, OSError, TypeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
