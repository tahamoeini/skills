#!/usr/bin/env python3
"""Install reviewed local packages; preview by default and never overwrite skills."""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SKILLS=ROOT/"skills"
REPO_URL="https://github.com/tahamoeini/skills"

def hashes(folder):
    result={}
    for p in folder.rglob("*"):
        if p.is_symlink():raise ValueError(f"symlink rejected: {p}")
        if p.is_file() and "__pycache__" not in p.parts and p.suffix!=".pyc":result[p.relative_to(folder).as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
    return dict(sorted(result.items()))

def canonical_target(raw):
    requested=raw.expanduser().absolute()
    if requested.is_symlink():raise ValueError("the destination itself is a symlink")
    # Resolve platform aliases such as macOS /var -> /private/var, then write
    # exclusively through the canonical path. Ancestor aliases are not followed later.
    target=requested.resolve(strict=False)
    if target.exists() and not target.is_dir():raise ValueError("target must be a directory")
    for parent in (target,*target.parents):
        if parent.is_symlink():raise ValueError(f"canonical target component is a symlink: {parent}")
    if target==ROOT or target.is_relative_to(ROOT):raise ValueError("install target must be outside registry checkout")
    return target

def assert_canonical_target(target):
    for parent in (target,*target.parents):
        if parent.is_symlink():raise ValueError(f"target changed to a symlink during installation: {parent}")
    if target.resolve(strict=False)!=target:raise ValueError("target path changed during installation")

def assert_destination_path(destination,target_root):
    try: relative=destination.absolute().relative_to(target_root)
    except ValueError: raise ValueError(f"destination escapes target root: {destination}") from None
    current=target_root
    if current.is_symlink():raise ValueError(f"target changed to a symlink during installation: {current}")
    for part in relative.parts:
        current=current/part
        if current.is_symlink():raise ValueError(f"destination path contains a symlink: {current}")
    if not destination.resolve(strict=False).is_relative_to(target_root):raise ValueError(f"destination resolves outside target root: {destination}")

def copy_tree_exclusive(source,destination,target_root):
    for item in sorted(source.rglob("*"),key=lambda p:p.relative_to(source).as_posix()):
        if item.is_symlink():raise ValueError(f"staged symlink rejected: {item}")
        rel=item.relative_to(source); dest=destination/rel
        assert_canonical_target(target_root)
        assert_destination_path(dest,target_root)
        if item.is_dir():
            dest.mkdir(exist_ok=True)
            if dest.is_symlink() or not dest.is_dir():raise ValueError(f"unsafe destination directory: {dest}")
        elif item.is_file():
            dest.parent.mkdir(parents=True,exist_ok=True)
            assert_canonical_target(target_root)
            assert_destination_path(dest,target_root)
            with dest.open("xb") as stream:
                with item.open("rb") as src:shutil.copyfileobj(src,stream,1024*1024)
        else:raise ValueError(f"unsupported package entry: {item}")

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("skills",nargs="+");p.add_argument("--target",required=True,type=Path,help="Explicit project-level skill directory; consult host docs");p.add_argument("--source-commit",required=True,help="Full reviewed commit hash");p.add_argument("--host",help="Optional host name/version for provenance");p.add_argument("--apply",action="store_true",help="Apply the reviewed preview")
    args=p.parse_args();stage=None;run_id=None;created_destinations=[];manifest_path=None;committed=False
    try:
        if not re.fullmatch(r"(?:[a-fA-F0-9]{40}|[a-fA-F0-9]{64})",args.source_commit):raise ValueError("use a complete reviewed commit hash")
        head=subprocess.run(["git","-C",str(ROOT),"rev-parse","HEAD"],check=True,capture_output=True,text=True).stdout.strip()
        status=subprocess.run(["git","-C",str(ROOT),"status","--porcelain","--untracked-files=all"],check=True,capture_output=True,text=True).stdout.strip()
        if head.lower()!=args.source_commit.lower() or status:raise ValueError("source checkout must be clean and at the reviewed commit")
        expected=json.loads((SKILLS/"CHECKSUMS.json").read_text(encoding="utf-8"))["packages"]
        registry={r["skill_id"]:r for r in json.loads((SKILLS/"REGISTRY.json").read_text(encoding="utf-8"))["skills"]}
        target=canonical_target(args.target)
        if len(set(args.skills))!=len(args.skills):raise ValueError("duplicate skill IDs")
        plan=[]
        for skill_id in args.skills:
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",skill_id) or skill_id not in registry:raise ValueError(f"unknown skill: {skill_id}")
            source=SKILLS/skill_id;destination=target/skill_id
            if source.is_symlink() or hashes(source)!=expected[skill_id]:raise ValueError(f"package integrity mismatch: {skill_id}")
            if destination.exists() or destination.is_symlink():raise ValueError(f"destination exists: {destination}; back it up separately before replacing")
            plan.append({"skill_id":skill_id,"version":registry[skill_id]["version"],"target":str(destination),"source_commit":head,"sha256":hashlib.sha256(json.dumps(expected[skill_id],sort_keys=True).encode()).hexdigest()})
        if not args.apply:
            print(json.dumps({"applied":False,"packages":plan,"target":str(target)},indent=2));return 0
        target.mkdir(parents=True,exist_ok=True);assert_canonical_target(target)
        run_id=uuid.uuid4().hex
        stage=Path(tempfile.mkdtemp(prefix=f".taha-skill-stage-{run_id}-",dir=target))
        journal=stage/"journal.jsonl"
        with journal.open("x",encoding="utf-8",newline="\n") as log:
            def record(event,**fields):
                log.write(json.dumps({"event":event,"time_utc":dt.datetime.now(dt.timezone.utc).isoformat(),**fields})+"\n");log.flush();os.fsync(log.fileno())
            record("stage-started",source_commit=head,requested=[x["skill_id"] for x in plan])
            # Stage and verify the entire request before publishing any skill.
            for item in plan:
                skill_id=item["skill_id"];staged=stage/skill_id;staged.mkdir()
                copy_tree_exclusive(SKILLS/skill_id,staged,target)
                if hashes(staged)!=expected[skill_id]:raise ValueError(f"staged package verification failed: {skill_id}")
                record("staged",skill_id=skill_id,sha256=item["sha256"])
            for item in plan:
                skill_id=item["skill_id"];destination=target/skill_id
                assert_canonical_target(target);record("publish-intent",skill_id=skill_id)
                destination.mkdir()  # Exclusive reservation; never replace an existing package.
                marker=destination/(".taha-install-in-progress-"+run_id)
                created={"destination":destination,"marker":marker,"run_id":run_id,"expected":expected[skill_id],"skill_id":skill_id}
                created_destinations.append(created)
                with marker.open("x",encoding="ascii",newline="\n") as stream:
                    stream.write(run_id+"\n");stream.flush();os.fsync(stream.fileno())
                copy_tree_exclusive(stage/skill_id,destination,target)
                marker.unlink()
                if hashes(destination)!=expected[skill_id]:raise ValueError(f"published package verification failed: {skill_id}")
                record("published",skill_id=skill_id)
        manifest_dir=target/".taha-skill-installs"
        assert_canonical_target(target)
        manifest_dir.mkdir(exist_ok=True)
        if manifest_dir.is_symlink() or manifest_dir.resolve()!=manifest_dir:raise ValueError("installation manifest directory is a symlink or changed path")
        manifest={"schema_version":1,"repository":REPO_URL,"source_commit":head,"host":args.host,"installed_at_utc":dt.datetime.now(dt.timezone.utc).isoformat(),"packages":[{"skill_id":x["skill_id"],"version":x["version"],"path":x["target"],"sha256":x["sha256"]} for x in plan]}
        manifest_path=manifest_dir/(run_id+".json")
        with manifest_path.open("x",encoding="utf-8",newline="\n") as stream:stream.write(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n");stream.flush();os.fsync(stream.fileno())
        committed=True
        cleanup_warning=None
        try:shutil.rmtree(stage);stage=None
        except OSError as cleanup_exc:cleanup_warning=f"staging cleanup needs attention at {stage}: {cleanup_exc}"
        result={"applied":True,"packages":plan,"manifest":str(manifest_path)}
        if cleanup_warning:result["warning"]=cleanup_warning
        print(json.dumps(result,indent=2));return 0
    except (OSError,ValueError,KeyError,subprocess.CalledProcessError) as exc:
        rolled_back=[];rollback_errors=[]
        if run_id is not None and not committed:
            if manifest_path is not None:
                try:manifest_path.unlink(missing_ok=True)
                except OSError as rollback_exc:rollback_errors.append(f"could not remove incomplete manifest {manifest_path}: {rollback_exc}")
            for item in reversed(created_destinations):
                destination=item["destination"]
                try:
                    assert_canonical_target(target)
                    if destination.is_symlink() or not destination.is_dir():
                        raise ValueError(f"destination changed during rollback: {destination}")
                    marker=item["marker"]
                    if marker.is_symlink():raise ValueError(f"installation marker changed during rollback: {marker}")
                    owned_marker=marker.is_file() and marker.read_text(encoding="ascii").strip()==run_id
                    complete_package=hashes(destination)==item["expected"]
                    empty_reservation=not any(destination.iterdir())
                    if owned_marker or complete_package or empty_reservation:
                        shutil.rmtree(destination)
                        rolled_back.append(item["skill_id"])
                    else:
                        raise ValueError(f"package changed after publication; preserved for manual recovery: {destination}")
                except (OSError,ValueError) as rollback_exc:
                    rollback_errors.append(str(rollback_exc))
        detail=f"ERROR: {exc}"
        if rolled_back:detail+=f"; rolled back packages: {', '.join(rolled_back)}"
        if rollback_errors:detail+="; rollback needs attention: "+"; ".join(rollback_errors)
        if stage is not None and stage.exists():detail+=f"; recovery staging and journal retained at {stage}. Inspect the journal before retrying."
        print(detail,file=sys.stderr);return 1
if __name__=="__main__":raise SystemExit(main())
