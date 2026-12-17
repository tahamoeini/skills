#!/usr/bin/env python3
"""Validate and preview a JSON source-to-destination file move plan; never moves files."""
import argparse
import json
import sys
from pathlib import Path

def inside(path, root):
    return path == root or root in path.parents

def has_symlink_component(path, root):
    current = root
    for part in path.relative_to(root).parts:
        current = current / part
        if current.is_symlink():
            return True
    return False

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path, help="Authorized source/destination root.")
    parser.add_argument("--plan", required=True, type=Path,
                        help='JSON file with {"moves":[{"src":"...","dst":"..."}]} using relative paths.')
    args = parser.parse_args()
    root = args.root.expanduser().resolve()
    if not root.is_dir():
        print("ERROR: root is not a directory", file=sys.stderr)
        return 2
    try:
        payload = json.loads(args.plan.read_text(encoding="utf-8"))
        moves = payload["moves"]
        if not isinstance(moves, list):
            raise ValueError("'moves' must be a list")
    except Exception as exc:
        print(f"ERROR: invalid plan: {exc}", file=sys.stderr)
        return 2

    sources, targets, issues = set(), set(), []
    rows = []
    for i, item in enumerate(moves, 1):
        try:
            src_rel, dst_rel = Path(item["src"]), Path(item["dst"])
            if src_rel.is_absolute() or dst_rel.is_absolute() or ".." in src_rel.parts or ".." in dst_rel.parts:
                raise ValueError("paths must be relative and cannot contain '..'")
            raw_src, raw_dst = root / src_rel, root / dst_rel
            if has_symlink_component(raw_src, root) or has_symlink_component(raw_dst, root):
                raise ValueError("symlink source or destination path is not allowed")
            src, dst = raw_src.resolve(), raw_dst.resolve()
            if not inside(src, root) or not inside(dst, root):
                raise ValueError("resolved path escapes authorized root")
            if not src.is_file():
                raise ValueError("source is not an existing regular file")
            if src in sources:
                raise ValueError("source appears more than once")
            target_key = str(dst).casefold()
            if target_key in targets:
                raise ValueError("multiple sources target the same path")
            sources.add(src)
            targets.add(target_key)
            rows.append((src_rel.as_posix(), dst_rel.as_posix(), src, dst))
        except Exception as exc:
            issues.append(f"move {i}: {exc}")

    dependencies = {}
    for src_rel, dst_rel, src, dst in rows:
        if src == dst:
            issues.append(f"source and target are identical: {src_rel}")
        elif dst in sources:
            dependencies[src] = dst
        elif dst.exists():
            issues.append(f"target already exists outside the move set: {dst_rel}")
        if any(parent.exists() and not parent.is_dir() for parent in dst.parents if inside(parent, root)):
            issues.append(f"target parent is a file: {dst_rel}")

    checked = set()
    for source in dependencies:
        chain = set()
        current = source
        while current in dependencies and current not in checked:
            if current in chain:
                issues.append(f"move cycle requires staging: {current.relative_to(root)}")
                break
            chain.add(current)
            current = dependencies[current]
        checked.update(chain)
    report = {
        "root": str(root),
        "move_count": len(rows),
        "moves": [{"src": src_name, "dst": dst_name} for src_name, dst_name, _, _ in rows],
        "issues": issues,
        "valid": not issues and len(rows) == len(moves),
        "applied": False
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["valid"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
