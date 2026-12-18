#!/usr/bin/env python3
"""Install complete, reviewed packages from this local registry; preview by default."""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


def hashes(folder):
    result = {}
    for p in sorted(folder.rglob("*")):
        if p.is_symlink():
            raise ValueError(f"symlink rejected: {p}")
        if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc":
            result[p.relative_to(folder).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("skills", nargs="+")
    p.add_argument("--target", required=True, type=Path, help="Explicit host skill directory (consult host docs)")
    p.add_argument("--source-commit", required=True, help="Commit previously resolved and reviewed by caller")
    p.add_argument("--apply", action="store_true")
    args = p.parse_args()
    try:
        if not re.fullmatch(r"[a-fA-F0-9]{40}|[a-fA-F0-9]{64}", args.source_commit):
            raise ValueError("use a complete reviewed commit hash")
        # Require a Git worktree so claimed provenance is checked, not inferred.
        head = subprocess.run(["git","-C",str(ROOT),"rev-parse","HEAD"],check=True,capture_output=True,text=True).stdout.strip()
        status = subprocess.run(["git","-C",str(ROOT),"status","--porcelain","--untracked-files=all"],check=True,capture_output=True,text=True).stdout.strip()
        if head.lower()!=args.source_commit.lower() or status:
            raise ValueError("source checkout must be clean and at the reviewed commit")
        expected = json.loads((SKILLS/"CHECKSUMS.json").read_text(encoding="utf-8"))["packages"]
        registry = {r["skill_id"]:r for r in json.loads((SKILLS/"REGISTRY.json").read_text(encoding="utf-8"))["skills"]}
        target = args.target.expanduser().absolute()
        if any(parent.is_symlink() for parent in (target,*target.parents)):
            raise ValueError("target or ancestor is a symlink")
        target = target.resolve()
        if target.is_relative_to(ROOT):
            raise ValueError("install target must be outside registry checkout")
        if len(set(args.skills)) != len(args.skills):
            raise ValueError("duplicate skill IDs")
        plan=[]
        for id in args.skills:
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",id) or id not in registry:
                raise ValueError(f"unknown skill: {id}")
            src=SKILLS/id; dst=target/id
            if src.is_symlink() or hashes(src)!=expected[id]:
                raise ValueError(f"package integrity mismatch: {id}")
            if dst.exists() or dst.is_symlink():
                raise ValueError(f"destination exists: {dst}; review existing installation and back it up separately")
            plan.append({"skill_id":id,"version":registry[id]["version"],"target":str(dst),"source_commit":head,"sha256":expected[id]})
        if not args.apply:
            print(json.dumps({"applied":False,"packages":plan},indent=2)); return 0
        target.mkdir(parents=True,exist_ok=True)
        for record in plan:
            id=record["skill_id"];dst=target/id
            # Reserve directory exclusively; never replace an existing package.
            dst.mkdir()
            try:
                for rel in expected[id]:
                    src=SKILLS/id/rel
                    dest=dst/rel
                    dest.parent.mkdir(parents=True,exist_ok=True)
                    with dest.open("xb") as stream: stream.write(src.read_bytes())
                if hashes(dst)!=expected[id]:
                    raise ValueError("copied package verification failed")
            except Exception:
                # Do not recursively delete a path if another actor changed it.
                raise ValueError(f"incomplete install at {dst}; inspect and remove only the newly created package if safe")
        print(json.dumps({"applied":True,"packages":plan},indent=2))
        return 0
    except (OSError,ValueError,KeyError,subprocess.CalledProcessError) as exc:
        print(f"ERROR: {exc}",file=sys.stderr);return 1


if __name__=="__main__":
    raise SystemExit(main())
