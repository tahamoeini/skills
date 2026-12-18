#!/usr/bin/env python3
"""Stage and apply same-filesystem file moves; no overwrites, recoverable journal.

Only use in a quiescent user-controlled tree. Requires hard-link support.
Retains staged originals on interruption or failure. Never auto-deletes them.
"""
import argparse
import errno
import hashlib
import json
import os
import sys
import tempfile
from pathlib import Path
from file_plan import checked_path, validate


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def apply(root, moves):
    original_root = Path(root)
    root = original_root.resolve()
    moves = [
        (root / src.relative_to(original_root), root / dst.relative_to(original_root))
        for src, dst in moves
    ]
    stage = Path(tempfile.mkdtemp(prefix=".move-stage-", dir=root))
    journal = stage / "journal.jsonl"
    rows = []
    try:
        with journal.open("x", encoding="utf-8") as log:
            def record(event, **fields):
                log.write(json.dumps({"event": event, **fields}) + "\n")
                log.flush()
                os.fsync(log.fileno())
            for i, (src, dst) in enumerate(moves):
                checked_path(root, src.relative_to(root).as_posix())
                checked_path(root, dst.relative_to(root).as_posix())
                temp = stage / str(i)
                sha = digest(src)
                record("planned", slot=str(i), src=src.relative_to(root).as_posix(), dst=dst.relative_to(root).as_posix(), sha256=sha)
                try:
                    os.link(src, temp, follow_symlinks=False)
                except OSError as exc:
                    if exc.errno == errno.EXDEV:
                        raise ValueError("source and staging directory are on different filesystems") from None
                    raise
                if not temp.is_file() or temp.is_symlink() or digest(temp) != sha:
                    raise ValueError("source changed during staging")
                rows.append((src, dst, temp, sha))
                record("staged", slot=str(i))
            # All data is retained in staging before any original name is removed.
            for i, (src, dst, temp, sha) in enumerate(rows):
                checked_path(root, src.relative_to(root).as_posix())
                if not os.path.samefile(src, temp) or digest(src) != sha:
                    raise ValueError("source changed; retain staged files for recovery")
                record("remove-source-intent", slot=str(i))
                src.unlink()
                record("source-removed", slot=str(i))
            for i, (src, dst, temp, sha) in enumerate(rows):
                checked_path(root, dst.relative_to(root).as_posix())
                dst.parent.mkdir(parents=True, exist_ok=True)
                checked_path(root, dst.relative_to(root).as_posix())
                record("publish-intent", slot=str(i))
                try:
                    os.link(temp, dst, follow_symlinks=False)  # Atomic no-clobber.
                except OSError as exc:
                    if exc.errno == errno.EXDEV:
                        raise ValueError("staging and destination directories are on different filesystems") from None
                    raise
                if digest(dst) != sha:
                    raise ValueError("destination validation failed")
                record("published", slot=str(i))
            record("complete")
        # Keep the stage and its journal even on success until the user verifies
        # results; hard links share content, so they are not independent backups.
        print(json.dumps({"applied": True, "journal": str(journal), "stage": str(stage), "reverse_plan": {"moves": [{"src": d.relative_to(root).as_posix(), "dst": s.relative_to(root).as_posix()} for s,d in moves]}}, indent=2))
        return 0
    except (ValueError, OSError) as exc:
        print(f"ERROR: {exc}; operation incomplete. Preserve {stage}; inspect journal and recover staged files without overwriting existing names.", file=sys.stderr)
        return 1


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", required=True, type=Path)
    p.add_argument("--plan", required=True, type=Path)
    p.add_argument("--apply", action="store_true")
    p.add_argument("--case-sensitive", action="store_true")
    args = p.parse_args()
    try:
        root = args.root.resolve()
        if not root.is_dir():
            raise ValueError("root must exist")
        moves, issues, cycles = validate(root, json.loads(args.plan.read_text(encoding="utf-8")), args.case_sensitive, allow_cycles=True)
        if issues:
            raise ValueError("; ".join(issues))
        if not args.apply:
            print(json.dumps({"applied": False, "moves": len(moves), "cycles": cycles}, indent=2))
            return 0
        if not moves:
            raise ValueError("empty plan")
        return apply(root, moves)
    except (ValueError, OSError, TypeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
