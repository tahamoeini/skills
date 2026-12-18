#!/usr/bin/env python3
"""Conservative exact-text replacement across bounded UTF-8 files; preview is the default."""
import argparse
import difflib
import os
import shutil
import stat
import sys
import tempfile
from pathlib import Path

DEFAULT_EXTENSIONS = {".txt", ".md", ".csv", ".log"}

def decode_bytes(raw):
    if raw.startswith(b"\xef\xbb\xbf"):
        return raw.decode("utf-8-sig"), "utf-8-sig"
    return raw.decode("utf-8"), "utf-8"

def within(path, root):
    return path == root or root in path.parents

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path, help="Target directory.")
    parser.add_argument("--glob", default="*.md", help="Filename glob, e.g. '*.md'.")
    parser.add_argument("--find", required=True, help="Exact, case-sensitive text to replace.")
    parser.add_argument("--replace", default="")
    parser.add_argument("--extensions", nargs="+", default=sorted(DEFAULT_EXTENSIONS), help="Explicit dotted extensions, e.g. .md .py (only UTF-8 text).")
    parser.add_argument("--apply", action="store_true", help="Write changes; default is dry-run.")
    parser.add_argument("--backup-dir", type=Path, help="Required for --apply; must be outside target root.")
    parser.add_argument("--show-diff", action="store_true", help="Print changed text (may reveal file contents).")
    parser.add_argument("--max-bytes", type=int, default=5 * 1024 * 1024)
    parser.add_argument("--max-diff-lines", type=int, default=80)
    args = parser.parse_args()

    root = args.root.expanduser().resolve()
    if not root.is_dir():
        print(f"ERROR: root is not a directory: {root}", file=sys.stderr)
        return 2
    if not args.find:
        print("ERROR: --find cannot be empty.", file=sys.stderr)
        return 2
    if args.max_bytes <= 0 or args.max_diff_lines < 0:
        print("ERROR: size limits must be positive and diff limit nonnegative.", file=sys.stderr)
        return 2

    extensions = {item.lower() for item in args.extensions}
    if any(not item.startswith(".") or len(item) < 2 or not item[1:].isalnum() for item in extensions):
        parser.error("--extensions expects dotted alphanumeric suffixes")
    if args.find == args.replace:
        print("WARNING: identical find and replacement; no changes planned.")
        return 0
    if Path(args.glob).is_absolute() or ".." in Path(args.glob).parts:
        parser.error("--glob must be relative to root")
    backup = None
    if args.apply:
        if args.backup_dir is None:
            print("ERROR: --apply requires --backup-dir outside the target root.", file=sys.stderr)
            return 2
        backup = args.backup_dir.expanduser().resolve()
        if within(backup, root):
            print("ERROR: backup directory must be outside the target root.", file=sys.stderr)
            return 2
        backup.mkdir(parents=True, exist_ok=True)

    files = []
    excluded = 0
    for candidate in root.rglob(args.glob):
        if candidate.is_symlink() or not candidate.is_file():
            continue
        path = candidate.resolve()
        if not within(path, root):
            continue
        if any(part.startswith(".") for part in candidate.relative_to(root).parts):
            continue
        if candidate.suffix.lower() in extensions:
            files.append(candidate)
        else:
            excluded += 1
    files.sort()

    if excluded:
        print(f"Excluded by extension: {excluded} file(s); use --extensions to opt in.")
    changed = skipped = failed = 0
    for path in files:
        try:
            if path.stat().st_size > args.max_bytes:
                print(f"SKIP oversized: {path}")
                skipped += 1
                continue
            source_stat = path.stat()
            raw = path.read_bytes()
            if b'\x00' in raw:
                print(f"SKIP binary data: {path}")
                skipped += 1
                continue
            text, encoding = decode_bytes(raw)
            count = text.count(args.find)
            if not count or args.find == args.replace:
                continue
            updated = text.replace(args.find, args.replace)
            print(f"{'APPLYING' if args.apply else 'DRY-RUN'}: {path} ({count} exact replacement(s))")
            if args.show_diff:
                diff = list(difflib.unified_diff(text.splitlines(True), updated.splitlines(True),
                                                 fromfile=str(path), tofile=str(path) + " (planned)"))
                for line in diff[:args.max_diff_lines]:
                    sys.stdout.write(line)
                if len(diff) > args.max_diff_lines:
                    print(f"... diff truncated ({len(diff)} lines total)")
            if not args.apply:
                changed += 1
                continue

            relative = path.relative_to(root)
            backup_path = backup / relative
            backup_path.parent.mkdir(parents=True, exist_ok=True)
            if not within(backup_path.parent.resolve(), backup):
                raise ValueError(f"Backup path escapes the backup directory: {backup_path}")
            try:
                with backup_path.open('xb') as backup_file:
                    backup_file.write(raw)
                    backup_file.flush()
                    os.fsync(backup_file.fileno())
            except FileExistsError as exc:
                raise ValueError('Backup already exists; choose a fresh backup directory') from exc
            shutil.copystat(path, backup_path)
            encoded = updated.encode("utf-8-sig" if encoding == "utf-8-sig" else "utf-8")
            fd, temp_name = tempfile.mkstemp(prefix=".safe-replace-", dir=str(path.parent))
            try:
                with os.fdopen(fd, "wb") as stream:
                    stream.write(encoded)
                    stream.flush()
                    os.fsync(stream.fileno())
                os.chmod(temp_name, stat.S_IMODE(source_stat.st_mode))
                if path.is_symlink() or not within(path.resolve(), root) or path.read_bytes() != raw:
                    raise IOError('source changed since it was read; review the new file')
                os.replace(temp_name, path)
            finally:
                if os.path.exists(temp_name):
                    os.unlink(temp_name)
            check, _ = decode_bytes(path.read_bytes())
            if check != updated:
                raise IOError("post-write validation mismatch; restore from the recorded backup")
            print(f"APPLIED: {path}")
            changed += 1
        except UnicodeDecodeError:
            print(f"SKIP unsupported encoding: {path}")
            skipped += 1
        except Exception as exc:
            print(f"ERROR: {path}: {exc}", file=sys.stderr)
            failed += 1

    print(f"{'Applied' if args.apply else 'Planned'}: {changed} file(s); skipped: {skipped}; failed: {failed}.")
    if not args.apply:
        print("Dry-run only. Review scope and counts; add --show-diff to display changed text.")
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())
