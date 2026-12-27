#!/usr/bin/env python3
"""Check package metadata, generated artifacts, links, tests and shared helpers."""
import argparse, json, re, subprocess, sys, tempfile
from pathlib import Path
from urllib.parse import unquote
try:
    import yaml
    import jsonschema
except ImportError as exc:
    raise SystemExit("Install repository validation dependencies with: python -m pip install -r requirements-dev.txt") from exc
import build_catalog

NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
VERSION = re.compile(r"^\d+\.\d+\.\d+(?:-[a-zA-Z0-9.-]+)?$")


def inspect(root, dirs):
    errors=[]
    for path in dirs:
        if path.is_symlink():
            errors.append(f"{path.relative_to(root)}: skill package directory must not be a symlink")
            continue
        main=path/'SKILL.md'
        try:
            m=build_catalog.meta(main)
            name=m.get("name")
            desc=m.get("description")
            metadata=m.get("metadata", {})
            if not isinstance(name,str) or name!=path.name or len(name)>64 or not NAME.fullmatch(name):
                errors.append(f"{main}: invalid directory-matching name")
            if not isinstance(desc,str) or not 1<=len(desc)<=1024:
                errors.append(f"{main}: description must be 1–1024 characters")
            if m.get("license")!="MIT":
                errors.append(f"{main}: expected MIT license")
            if not isinstance(metadata,dict) or not VERSION.fullmatch(str(metadata.get("version",""))) or metadata.get("maturity") not in {"experimental","beta","stable","deprecated"}:
                errors.append(f"{main}: invalid version/maturity")
            if len(main.read_text(encoding="utf-8").splitlines())>500:
                errors.append(f"{main}: exceeds 500 lines")
            build_catalog.cases(path/"evals/test-cases.md",path.name)
        except (OSError,ValueError,TypeError,yaml.YAMLError) as exc:
            errors.append(f"{main}: {exc}")
    if not dirs: errors.append("No skill packages found")
    for path in root.rglob("*.md"):
        if any(part in {".git","__pycache__"} for part in path.relative_to(root).parts): continue
        content=path.read_text(encoding="utf-8")
        content=re.sub(r"(?ms)^ *```[^\n]*\n.*?^ *```[^\n]*$", "",content)
        for href in re.findall(r"\]\(([^\s)]+)\)",content):
            local=unquote(href.split("#",1)[0])
            if not local or ":" in local or local.startswith("/"): continue
            resolved=(path.parent/local).resolve()
            if not resolved.is_relative_to(root) or not resolved.exists():
                errors.append(f"{path.relative_to(root)}: broken or escaping local link {local}")
    try:
        # Keep the optional --root argument functional for external checkout validation.
        build_catalog.ROOT=root
        build_catalog.SKILLS=root/"skills"
        for path, content in build_catalog.generated().items():
            if not path.exists() or path.read_text(encoding="utf-8")!=content:
                errors.append(f"{path}: generated artifact drift; run build_catalog.py")
                if path == root / "skills/CHECKSUMS.json":
                    expected = json.loads(content)["packages"]
                    errors.extend(build_catalog.check_checksum_drift(root, expected))
        checks=[
            (root/"skills/collection.json",root/"schemas/collection.schema.json"),
            (root/"skills/REGISTRY.json",root/"schemas/registry.schema.json"),
            (root/"evals/cases.json",root/"evals/schema.json"),
        ]
        for data_path,schema_path in checks:
            schema=json.loads(schema_path.read_text(encoding="utf-8"))
            validator=jsonschema.validators.validator_for(schema)
            validator.check_schema(schema)
            validator(schema,format_checker=jsonschema.FormatChecker()).validate(json.loads(data_path.read_text(encoding="utf-8")))
        dependency_check=subprocess.run([sys.executable,str(root/"scripts/check_dependencies.py"),"--root",str(root)],capture_output=True,text=True)
        if dependency_check.returncode:
            errors.append("dependency alignment: "+(dependency_check.stdout+dependency_check.stderr).strip())
    except (OSError,ValueError,KeyError,TypeError,yaml.YAMLError,jsonschema.ValidationError) as exc:
        errors.append(f"catalog/evals: {exc}")
    for source,name in [("safe-batch-text-replacement","safe_replace.py"),("safe-file-batch-organizer","file_plan.py"),("safe-file-batch-organizer","plan_apply.py")]:
        a=root/"skills"/source/"scripts"/name
        b=root/"skills/safe-batch-file-text-automator/scripts"/name
        if not a.is_file() or not b.is_file() or a.read_bytes()!=b.read_bytes():
            errors.append(f"shared helper drift: {name}")
    return errors


def run_smoke_tests(root):
    results=[]
    with tempfile.TemporaryDirectory(prefix='skills-smoke-') as td:
        temp=Path(td)
        old=temp/'old.md'; new=temp/'new.md'
        old.write_text('First.\n\nMove me.\n\nLast.\n',encoding='utf-8')
        new.write_text('First.\n\nLast.\n\nMove me.\n',encoding='utf-8')
        r=subprocess.run([sys.executable,str(root/'skills/document-diff-auditor/scripts/compare_text.py'),str(old),str(new)],capture_output=True,text=True)
        if r.returncode: raise RuntimeError('compare_text failed: '+r.stderr)
        report=json.loads(r.stdout)
        if report['summary']['moved'] != 1 or report['summary']['added'] or report['summary']['deleted']:
            raise RuntimeError('compare_text did not classify unique move correctly')
        results.append('compare_text: unique move classified')
        target=temp/'target'; target.mkdir(); source=target/'sample.md'; source.write_text('old text\n',encoding='utf-8')
        r=subprocess.run([sys.executable,str(root/'skills/safe-batch-file-text-automator/scripts/safe_replace.py'),'--root',str(target),'--glob','*.md','--find','old','--replace','new'],capture_output=True,text=True)
        if r.returncode or source.read_text(encoding='utf-8')!='old text\n': raise RuntimeError('safe_replace dry-run modified or failed')
        results.append('safe_replace: dry-run leaves source unchanged')
        sample=root/'skills/evidence-to-infographic/assets/content-model.example.json'
        r=subprocess.run([sys.executable,str(root/'skills/evidence-to-infographic/scripts/validate_infographic.py'),str(sample)],capture_output=True,text=True)
        if r.returncode: raise RuntimeError('validate_infographic rejected example: '+r.stdout+r.stderr)
        malformed=temp/'bad.json'; malformed.write_text('{"title":"x","purpose":"y","sections":[{"heading":"h","claims":[]}],"sources":[],"charts":[{"data":null}]}',encoding='utf-8')
        r=subprocess.run([sys.executable,str(root/'skills/evidence-to-infographic/scripts/validate_infographic.py'),str(malformed)],capture_output=True,text=True)
        if r.returncode != 1: raise RuntimeError('validate_infographic did not reject malformed charts')
        results.append('validate_infographic: example accepted and malformed chart rejected')
        import zipfile
        docx=temp/'minimal.docx'
        xml='<?xml version="1.0" encoding="UTF-8"?><w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr><w:r><w:t>Heading</w:t></w:r></w:p><w:tbl/></w:body></w:document>'
        with zipfile.ZipFile(docx,'w',zipfile.ZIP_DEFLATED) as z: z.writestr('word/document.xml',xml)
        r=subprocess.run([sys.executable,str(root/'skills/long-document-integrity-editor/scripts/inventory_docx.py'),str(docx)],capture_output=True,text=True)
        if r.returncode: raise RuntimeError('inventory_docx failed: '+r.stderr)
        report=json.loads(r.stdout)
        if report['heading_count']!=1 or report['table_count']!=1: raise RuntimeError('inventory_docx missed fixture structure')
        results.append('inventory_docx: minimal DOCX structure inventoried')
    return results

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path('.'))
    p.add_argument('--run-tests',action='store_true',help='Run optional isolated utility smoke checks.')
    p.add_argument('--format',choices=('text','json'),default='text')
    args=p.parse_args(); root=args.root.expanduser().resolve()
    skills=root/'skills'
    if not skills.is_dir():
        print(f'ERROR: missing skills directory: {skills}',file=sys.stderr); return 2
    dirs=sorted(x for x in skills.iterdir() if x.is_dir() and x.name!='__pycache__')
    errors=[]
    errors.extend(inspect(root, dirs))
    results=[]
    if args.run_tests and not errors:
        try: results=run_smoke_tests(root)
        except Exception as exc: errors.append(f'smoke checks: {exc}')
    payload={'skill_count':len(dirs),'errors':errors,'smoke_checks':results}
    if args.format=='json': print(json.dumps(payload,indent=2))
    else:
        print(f"Skills inspected: {len(dirs)}")
        for error in errors: print('ERROR:',error)
        for result in results: print('PASS:',result)
        if args.run_tests: print(f"Smoke checks: {len(results)} passed")
    return 1 if errors else 0

if __name__ == '__main__': raise SystemExit(main())
