#!/usr/bin/env python3
"""Conservative batch text replacement. Dry-run by default; backups required for --apply."""
import argparse, os, sys, tempfile
from pathlib import Path
from datetime import datetime
import shutil

MAX_BYTES = 5 * 1024 * 1024
DEFAULT_EXTENSIONS = {".txt", ".md", ".csv", ".log"}

def decode_bytes(raw):
    if raw.startswith(b"\xef\xbb\xbf"):
        return raw.decode("utf-8-sig"), "utf-8-sig"
    return raw.decode("utf-8"), "utf-8"

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", required=True, type=Path, help="Target directory.")
    p.add_argument("--glob", default="*.md", help="Filename glob, e.g. '*.md'.")
    p.add_argument("--find", required=True)
    p.add_argument("--replace", default="")
    p.add_argument("--apply", action="store_true", help="Actually write changes; otherwise dry-run.")
    p.add_argument("--backup-dir", type=Path, help="Required for --apply; must be outside target root.")
    p.add_argument("--max-bytes", type=int, default=MAX_BYTES)
    args = p.parse_args()

    root = args.root.expanduser().resolve()
    if not root.is_dir():
        print(f"ERROR: root is not a directory: {root}", file=sys.stderr); return 2
    if not args.find:
        print("ERROR: --find cannot be empty.", file=sys.stderr); return 2
    backup = None
    if args.apply:
        if args.backup_dir is None:
            print("ERROR: --apply requires --backup-dir outside the target root.", file=sys.stderr); return 2
        backup = args.backup_dir.expanduser().resolve()
        if backup == root or root in backup.parents:
            print("ERROR: backup directory must be outside the target root.", file=sys.stderr); return 2
        backup.mkdir(parents=True, exist_ok=True)

    files = sorted(x for x in root.rglob(args.glob)
                   if x.is_file() and not x.is_symlink()
                   and x.suffix.lower() in DEFAULT_EXTENSIONS
                   and not any(part.startswith(".") for part in x.relative_to(root).parts))
    changed, skipped, failed = 0, 0, 0
    for path in files:
        try:
            if path.stat().st_size > args.max_bytes:
                print(f"SKIP oversized: {path}"); skipped += 1; continue
            raw = path.read_bytes()
            text, encoding = decode_bytes(raw)
            count = text.count(args.find)
            if count == 0:
                continue
            print(f"{'APPLY' if args.apply else 'DRY-RUN'}: {path} ({count} replacement(s))")
            changed += 1
            if not args.apply:
                continue
            rel = path.relative_to(root)
            backup_path = backup / rel
            backup_path.parent.mkdir(parents=True, exist_ok=True)
            if backup_path.exists():
                raise FileExistsError(f"Backup already exists; refusing to overwrite: {backup_path}")
            shutil.copy2(path, backup_path)
            updated = text.replace(args.find, args.replace)
            encoded = updated.encode("utf-8-sig" if encoding == "utf-8-sig" else "utf-8")
            fd, temp_name = tempfile.mkstemp(prefix=".safe-replace-", dir=str(path.parent))
            try:
                with os.fdopen(fd, "wb") as f:
                    f.write(encoded); f.flush(); os.fsync(f.fileno())
                os.replace(temp_name, path)
            finally:
                if os.path.exists(temp_name):
                    os.unlink(temp_name)
        except UnicodeDecodeError:
            print(f"SKIP unsupported encoding: {path}"); skipped += 1
        except Exception as exc:
            print(f"ERROR: {path}: {exc}", file=sys.stderr); failed += 1
    mode = "Applied" if args.apply else "Planned"
    print(f"{mode}: {changed} file(s); skipped: {skipped}; failed: {failed}.")
    if not args.apply:
        print("Dry-run only. Review the file list, then rerun with --apply and an external --backup-dir.")
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())
