#!/usr/bin/env python3
"""Generate catalog, manifest, structured eval cases and package digests from source files."""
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
GROUPS = {
    "Product and engineering": ["product-management-and-specification", "fintech-payments-product-specifier", "business-analysis-and-requirements", "software-requirements-specifier", "api-integration-contract-reviewer", "product-analytics-and-experimentation", "data-quality-validation-auditor", "evidence-driven-technical-troubleshooter"],
    "AI and workflows": ["ai-model-workflow-benchmark-selector", "ai-model-evaluation-troubleshooter", "ai-agent-workflow-architect", "ai-workflow-security-privacy-reviewer", "complex-workflow-mapper", "workflow-failure-analysis", "experience-to-skill-extractor", "project-skill-orchestrator"],
    "Research and evidence": ["research-resource-discovery", "evidence-synthesis-and-appraisal", "research-design-methodology-auditor", "reference-record-verifier", "citation-consistency-auditor", "reference-recovery-citation-auditor", "evidence-driven-document-enricher", "research-to-document-enricher"],
    "Writing and documents": ["book-manuscript-developmental-reviewer", "manuscript-copy-and-line-editor", "long-document-integrity-editor", "document-diff-auditor", "document-revision-integrity-manager", "multilingual-document-formatter-qa", "persian-document-formatter-qa"],
    "Visual communication": ["evidence-to-infographic", "evidence-to-visual-publication", "presentation-architecture-and-storytelling", "thesis-defense-presentation-planner"],
    "File automation": ["safe-batch-text-replacement", "safe-file-batch-organizer", "safe-batch-file-text-automator"],
}
RELATIONS = [
("product-management-and-specification", "fintech-payments-product-specifier", "specialize"),
("product-management-and-specification", "business-analysis-and-requirements", "handoff"),
("business-analysis-and-requirements", "software-requirements-specifier", "handoff"),
("software-requirements-specifier", "api-integration-contract-reviewer", "handoff"),
("product-management-and-specification", "product-analytics-and-experimentation", "handoff"),
("data-quality-validation-auditor", "product-analytics-and-experimentation", "handoff"),
("ai-agent-workflow-architect", "ai-workflow-security-privacy-reviewer", "handoff"),
("ai-model-workflow-benchmark-selector", "ai-model-evaluation-troubleshooter", "alternative"),
("complex-workflow-mapper", "workflow-failure-analysis", "alternative"),
("evidence-driven-technical-troubleshooter", "workflow-failure-analysis", "alternative"),
("research-resource-discovery", "evidence-synthesis-and-appraisal", "handoff"),
("research-design-methodology-auditor", "research-resource-discovery", "optional"),
("reference-record-verifier", "reference-recovery-citation-auditor", "integrated"),
("citation-consistency-auditor", "reference-recovery-citation-auditor", "integrated"),
("evidence-driven-document-enricher", "research-to-document-enricher", "integrated"),
("evidence-synthesis-and-appraisal", "research-to-document-enricher", "integrated"),
("document-diff-auditor", "document-revision-integrity-manager", "integrated"),
("long-document-integrity-editor", "document-revision-integrity-manager", "integrated"),
("book-manuscript-developmental-reviewer", "manuscript-copy-and-line-editor", "handoff"),
("multilingual-document-formatter-qa", "persian-document-formatter-qa", "specialize"),
("presentation-architecture-and-storytelling", "thesis-defense-presentation-planner", "specialize"),
("evidence-to-infographic", "evidence-to-visual-publication", "integrated"),
("safe-batch-text-replacement", "safe-batch-file-text-automator", "integrated"),
("safe-file-batch-organizer", "safe-batch-file-text-automator", "integrated"),
("experience-to-skill-extractor", "project-skill-orchestrator", "alternative"),
]


def meta(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---":
        raise ValueError(f"{path}: missing frontmatter")
    end = lines.index("---", 1)
    data = yaml.safe_load("\n".join(lines[1:end]))
    if not isinstance(data, dict):
        raise ValueError(f"{path}: invalid YAML")
    return data


def cases(path, skill):
    text = path.read_text(encoding="utf-8")
    headings = list(re.finditer(r"(?m)^### Case (\d+): (.+)$", text))
    results = []
    for i, match in enumerate(headings):
        body = text[match.end():headings[i+1].start() if i+1<len(headings) else len(text)]
        a = re.search(r"(?m)^\*\*Should activate:\*\* (yes|no)$", body)
        p = re.search(r"(?ms)^\*\*(?:Prompt|Input/scenario):\*\*\s*(.*?)(?=^\*\*(?:Expected|Expected behavior):\*\*)", body)
        e = re.search(r"(?ms)^\*\*(?:Expected|Expected behavior):\*\*\s*(.*?)(?=^\*\*(?:Pass criteria|Rubric|Should activate):\*\*|\Z)", body)
        if not (a and p and e and p.group(1).strip() and e.group(1).strip()):
            raise ValueError(f"{path}: invalid case {match.group(1)}")
        results.append({"id": f"{skill}:{match.group(1)}", "skill": skill, "title": match.group(2), "should_activate": a.group(1)=="yes", "prompt": p.group(1).strip(), "expected_behavior": e.group(1).strip()})
    if not any(c["should_activate"] for c in results) or not any(not c["should_activate"] for c in results):
        raise ValueError(f"{path}: requires positive and negative cases")
    if len({c["id"] for c in results}) != len(results):
        raise ValueError(f"{path}: duplicate case IDs")
    return results


def package_files(folder):
    for p in sorted(folder.rglob("*")):
        if p.is_symlink():
            raise ValueError(f"symlink in package: {p}")
        if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc":
            yield p


def generated():
    out = {}
    groups = {id: group for group, ids in GROUPS.items() for id in ids}
    dirs = {p.name: p for p in SKILLS.iterdir() if p.is_dir() and (p/"SKILL.md").is_file()}
    if set(groups) != set(dirs):
        raise ValueError(f"categories mismatch: {set(groups)^set(dirs)}")
    records, all_cases, digests = [], [], {}
    for id, folder in sorted(dirs.items()):
        m = meta(folder/"SKILL.md")
        if m["name"] != id:
            raise ValueError(f"name mismatch {id}")
        c = cases(folder/"evals/test-cases.md", id)
        all_cases.extend(c)
        files = list(package_files(folder))
        tools = ["file access"] if any(p.suffix==".py" for p in files) else []
        if any(p.suffix==".py" for p in files): tools.append("Python 3.11+ (optional helper)")
        if id=="research-resource-discovery": tools.append("network/search (optional discovery)")
        if id=="persian-document-formatter-qa": tools += ["lxml (audit)", "desktop Word (optional VBA)"]
        if id=="evidence-to-infographic": tools.append("jsonschema (optional validator)")
        related = sorted({b if a==id else a for a,b,_ in RELATIONS if id in (a,b)})
        records.append({"skill_id":id,"description":m["description"],"version":m["metadata"]["version"],"maturity":m["metadata"]["maturity"],"main_file":id+"/SKILL.md","category":groups[id],"tags":id.split("-"),"related_skills":related,"negative_triggers":[z["prompt"] for z in c if not z["should_activate"]],"compatibility":m.get("compatibility","Agent Skills-compatible host or manual instructions; host behavior unmeasured"),"optional_tools":tools,"last_evaluated":None,"eval_score":None})
        digests[id] = {p.relative_to(folder).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    for a,b,_ in RELATIONS:
        if a not in dirs or b not in dirs: raise ValueError("unknown related skill")
    def put(rel,data):
        out[ROOT/rel] = data if isinstance(data,str) else json.dumps(data,ensure_ascii=False,indent=2)+"\n"
    put("skills/REGISTRY.json", {"schema_version":1,"skills":records,"relationships":[{"from":a,"to":b,"type":kind,"required":False} for a,b,kind in RELATIONS]})
    stream=io.StringIO(newline="")
    cols=list(records[0]); w=csv.DictWriter(stream,fieldnames=cols,lineterminator="\n");w.writeheader()
    for rec in records: w.writerow({k:json.dumps(v,ensure_ascii=False) if isinstance(v,list) else v for k,v in rec.items()})
    put("skills/MANIFEST.csv",stream.getvalue())
    lines=["# Skills","",f"This repository contains **{len(records)} independently installable beta skills**. Generated from package metadata and the category/relationship definitions in the [catalog builder](../scripts/build_catalog.py).", "", "Choose the smallest package that covers the main deliverable; related skills are optional. See [installation](../docs/INSTALL.md), [compatibility](../docs/COMPATIBILITY.md), and [routing relationships](../docs/SKILL_RELATIONSHIPS.md)."]
    by_id={r["skill_id"]:r for r in records}
    for group, ids in GROUPS.items():
        lines += ["",f"## {group}","","| Skill | When to use | Version |","|---|---|---|"]
        for id in ids:
            r=by_id[id];lines.append(f"| [{id}]({id}/SKILL.md) | {r['description'].replace('|','/')} | {r['version']} |")
    put("skills/README.md","\n".join(lines)+"\n")
    put("docs/SKILLS_CATALOG.md",f"# Skills catalog\n\nBrowse the [current catalog](../skills/README.md) for all {len(records)} skill packages. The [JSON registry](../skills/REGISTRY.json) and [CSV manifest](../skills/MANIFEST.csv) provide machine-readable routing metadata.\n")
    put("skills/CHECKSUMS.json",{"algorithm":"sha256","packages":digests})
    put("evals/cases.json",{"schema_version":1,"status":"designed-not-measured","cases":all_cases})
    return out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    drift=[]
    for path, content in generated().items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content: drift.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(content,encoding="utf-8",newline="\n")
    if drift: print("Generated artifact drift:",", ".join(drift)); return 1
    return 0


if __name__=="__main__":
    raise SystemExit(main())
