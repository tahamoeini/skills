#!/usr/bin/env python3
"""Generate catalogs, machine-readable metadata, evaluation cases, and package digests."""
import argparse
import csv
import hashlib
import io
import json
import re
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
RELATION_TYPES = {"specialize", "handoff", "alternative", "integrated", "optional"}

def json_text(data):
    return json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n"

def load_collection(root=None):
    path=(root or ROOT)/"skills"/"collection.json"
    data=json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or not isinstance(data.get("skills"),dict) or not isinstance(data.get("relationships"),list):
        raise ValueError(f"{path}: expected collection schema version 1")
    for skill_id, item in data["skills"].items():
        if not isinstance(item,dict) or not isinstance(item.get("category"),str) or not item["category"].strip():
            raise ValueError(f"{path}: invalid category for {skill_id}")
        for field in ("tags", "synonyms", "tools"):
            if not isinstance(item.get(field),list) or not all(isinstance(v,str) and v.strip() for v in item[field]):
                raise ValueError(f"{path}: {skill_id}.{field} must be a non-empty-string list")
        if data["skills"][skill_id].get("network_access", "none") not in {"none", "optional", "required"}:
            raise ValueError(f"{path}: invalid network_access for {skill_id}")
        if not isinstance(item.get("aliases",[]),list) or not all(isinstance(v,str) and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",v) for v in item.get("aliases",[])):
            raise ValueError(f"{path}: {skill_id}.aliases must contain valid skill IDs")
    return data

def meta(path):
    lines=path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0]!="---": raise ValueError(f"{path}: missing frontmatter")
    try: data=yaml.safe_load("\n".join(lines[1:lines.index("---",1)]))
    except (ValueError,yaml.YAMLError) as exc: raise ValueError(f"{path}: invalid YAML: {exc}") from exc
    if not isinstance(data,dict): raise ValueError(f"{path}: invalid frontmatter")
    return data

def cases(path, skill):
    text=path.read_text(encoding="utf-8")
    heads=list(re.finditer(r"(?m)^### Case (\d+): (.+)$",text)); result=[]
    for i,m in enumerate(heads):
        body=text[m.end():heads[i+1].start() if i+1<len(heads) else len(text)]
        activate=re.search(r"(?m)^\*\*Should activate:\*\* (yes|no)$",body)
        prompt=re.search(r"(?ms)^\*\*(?:Prompt|Input/scenario):\*\*\s*(.*?)(?=^\*\*(?:Expected|Expected behavior):\*\*)",body)
        expected=re.search(r"(?ms)^\*\*(?:Expected|Expected behavior):\*\*\s*(.*?)(?=^\*\*(?:Pass criteria|Rubric|Should activate):\*\*|\Z)",body)
        if not (activate and prompt and expected and prompt.group(1).strip() and expected.group(1).strip()): raise ValueError(f"{path}: invalid case {m.group(1)}")
        result.append({"id":f"{skill}:{m.group(1)}","skill":skill,"title":m.group(2),"should_activate":activate.group(1)=="yes","expected_skills":[skill] if activate.group(1)=="yes" else [],"prompt":prompt.group(1).strip(),"expected_behavior":expected.group(1).strip()})
    if not any(c["should_activate"] for c in result) or not any(not c["should_activate"] for c in result): raise ValueError(f"{path}: requires positive and negative cases")
    return result

def package_files(folder):
    paths=[]
    for p in folder.rglob("*"):
        if p.is_symlink(): raise ValueError(f"symlink in package: {p}")
        if p.is_file() and "__pycache__" not in p.parts and p.suffix!=".pyc": paths.append(p)
    return sorted(paths,key=lambda p:p.relative_to(folder).as_posix())

def generated(root=None):
    root=(root or ROOT).resolve(); skills=root/"skills"; collection=load_collection(root)
    directories={p.name:p for p in skills.iterdir() if not p.is_symlink() and p.is_dir() and (p/"SKILL.md").is_file()}
    metadata=collection["skills"]
    if set(metadata)!=set(directories): raise ValueError(f"collection/package mismatch: {sorted(set(metadata)^set(directories))}")
    records=[]; all_cases=[]; digests={}
    all_ids=set(directories)
    alias_owner={}
    for skill_id,config in metadata.items():
        for alias in config.get("aliases",[]):
            if alias in all_ids: raise ValueError(f"alias {alias} collides with a canonical skill ID")
            if alias in alias_owner: raise ValueError(f"duplicate skill alias {alias}: {alias_owner[alias]} and {skill_id}")
            alias_owner[alias]=skill_id
    for skill_id,folder in sorted(directories.items()):
        m=meta(folder/"SKILL.md"); config=metadata[skill_id]
        if m.get("name")!=skill_id: raise ValueError(f"name mismatch: {skill_id}")
        local_cases=cases(folder/"evals"/"test-cases.md",skill_id); all_cases.extend(local_cases)
        files=package_files(folder)
        has_py=any(p.suffix==".py" for p in files)
        optional_tools=list(config["tools"])
        if has_py: optional_tools += ["file access", "Python 3.11+ (optional helper)"]
        if skill_id=="persian-document-formatter-qa": optional_tools += ["lxml (audit)","desktop Word (optional VBA)"]
        if skill_id=="evidence-to-infographic": optional_tools += ["jsonschema (optional validator)"]
        related=sorted({r["to"] if r["from"]==skill_id else r["from"] for r in collection["relationships"] if skill_id in (r["from"],r["to"])})
        network=config.get("network_access", "none")
        records.append({"skill_id":skill_id,"description":m["description"],"version":m["metadata"]["version"],"maturity":m["metadata"]["maturity"],"main_file":f"{skill_id}/SKILL.md","category":config["category"],"tags":config["tags"],"synonyms":config["synonyms"],"tool_terms":config["tools"],"aliases":config.get("aliases",[]),"related_skills":related,"negative_triggers":[c["prompt"] for c in local_cases if not c["should_activate"]],"compatibility":m.get("compatibility","Agent Skills-compatible host or manual instructions; host behavior unmeasured"),"host_requirements":["Agent Skills-compatible host or manual use"],"required_tools":[],"optional_tools":optional_tools,"network_access":network,"last_evaluated":None,"eval_score":None})
        digests[skill_id]={p.relative_to(folder).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    relationship_keys=set()
    for rel in collection["relationships"]:
        if not isinstance(rel,dict) or rel.get("from") not in directories or rel.get("to") not in directories or rel.get("from")==rel.get("to") or rel.get("type") not in RELATION_TYPES or not isinstance(rel.get("required"),bool):
            raise ValueError(f"invalid skill relationship: {rel}")
        key=(rel["from"],rel["to"],rel["type"])
        if key in relationship_keys: raise ValueError(f"duplicate skill relationship: {key}")
        relationship_keys.add(key)
    multi_path=root/"evals"/"multi-skill-cases.json"
    multi=json.loads(multi_path.read_text(encoding="utf-8")) if multi_path.exists() else []
    if not isinstance(multi,list): raise ValueError("evals/multi-skill-cases.json must contain an array")
    for item in multi:
        if not isinstance(item,dict) or not item.get("expected_skills") or not set(item["expected_skills"]).issubset(directories) or item.get("skill") not in item["expected_skills"]:
            raise ValueError(f"invalid multi-skill evaluation case: {item}")
    all_cases.extend(multi)
    outputs={}
    def put(rel,data): outputs[root/rel]=data if isinstance(data,str) else json_text(data)
    put("skills/REGISTRY.json",{"schema_version":2,"skills":records,"relationships":collection["relationships"]})
    buffer=io.StringIO(newline=""); columns=list(records[0]); writer=csv.DictWriter(buffer,fieldnames=columns,lineterminator="\n");writer.writeheader()
    for rec in records: writer.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v for k,v in rec.items()})
    put("skills/MANIFEST.csv",buffer.getvalue())
    grouped={}
    for rec in records: grouped.setdefault(rec["category"],[]).append(rec)
    lines=["# Skills","",f"This repository contains **{len(records)} independently installable beta skills**. Generated from metadata and [collection.json](collection.json).","","Use the [discovery tool](../scripts/find_skills.py) to shortlist candidates. Check full skill instructions and negative cases before selection. See [installation](../docs/INSTALL.md), [compatibility](../docs/COMPATIBILITY.md), and [routing relationships](../docs/SKILL_RELATIONSHIPS.md)."]
    lines += ["", "For per-package source revision and last path-change dates, run [`python scripts/skill_status.py`](../docs/QUALITY.md#per-package-provenance) from a clean, complete Git checkout. This is provenance and freshness information, not an evaluation or quality score."]
    for group,items in grouped.items():
        lines += ["",f"## {group}","","| Skill | When to use | Tags | Version |","|---|---|---|---|"]
        for rec in items: lines.append(f"| [{rec['skill_id']}]({rec['skill_id']}/SKILL.md) | {rec['description'].replace('|','/')} | {', '.join(rec['tags'])} | {rec['version']} |")
    put("skills/README.md","\n".join(lines)+"\n")
    put("docs/SKILLS_CATALOG.md",f"# Skills catalog\n\nBrowse the [current catalog](../skills/README.md) for all {len(records)} packages. The [JSON registry](../skills/REGISTRY.json) and [CSV manifest](../skills/MANIFEST.csv) provide machine-readable routing metadata.\n")
    put("skills/CHECKSUMS.json",{"algorithm":"sha256","packages":digests})
    put("evals/cases.json",{"schema_version":2,"status":"designed-not-measured","cases":all_cases})
    return outputs

def check_checksum_drift(root, expected):
    path=root/"skills/CHECKSUMS.json"
    if not path.exists(): return ["skills/CHECKSUMS.json missing"]
    try: current=json.loads(path.read_text(encoding="utf-8")).get("packages",{})
    except (ValueError,OSError) as exc: return [f"skills/CHECKSUMS.json invalid: {exc}"]
    errors=[]
    for sid in sorted(set(current)|set(expected)):
        old=current.get(sid,{}); new=expected.get(sid,{})
        for rel in sorted(set(old)|set(new)):
            if old.get(rel)!=new.get(rel): errors.append(f"checksum mismatch: {sid}/{rel} ({'added' if rel not in old else 'missing' if rel not in new else 'content changed'})")
    return errors

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--check",action="store_true");parser.add_argument("--root",type=Path,default=ROOT);args=parser.parse_args()
    root=args.root.expanduser().resolve(); outputs=generated(root); drift=[]
    if args.check:
        for path,content in outputs.items():
            if not path.exists() or path.read_text(encoding="utf-8")!=content: drift.append(path.relative_to(root).as_posix())
        if "skills/CHECKSUMS.json" in drift:
            expected=json.loads(outputs[root/"skills/CHECKSUMS.json"])["packages"]
            drift.extend(check_checksum_drift(root,expected))
        if drift:
            print("Generated artifact drift:")
            for item in drift: print(" - "+item)
            return 1
    else:
        for path,content in outputs.items(): path.parent.mkdir(parents=True,exist_ok=True);path.write_text(content,encoding="utf-8",newline="\n")
    return 0
if __name__=="__main__": raise SystemExit(main())
