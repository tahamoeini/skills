#!/usr/bin/env python3
"""Check repository skill structure and optionally run isolated utility smoke checks."""
import argparse, csv, json, re, subprocess, sys, tempfile
from pathlib import Path

NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

def description_text(raw):
    """Read the repository's plain or JSON-quoted single-line YAML scalar."""
    value = raw.strip()
    if value.startswith('"'):
        value = json.loads(value)
    return value


def inspect_manifest(skills, directories):
    manifest = skills / 'MANIFEST.csv'
    if not manifest.is_file():
        return [f"{manifest}: missing"]
    errors = []
    packages = {path.name: path for path in directories}
    seen = set()
    with manifest.open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream)
        required = {'skill_id', 'description', 'version', 'maturity', 'main_file'}
        if not required.issubset(reader.fieldnames or []):
            return [f"{manifest}: missing required columns"]
        for row in reader:
            skill_id = row['skill_id']
            if skill_id in seen:
                errors.append(f"{manifest}: duplicate skill {skill_id}")
            seen.add(skill_id)
            expected = f'{skill_id}/SKILL.md'
            if skill_id not in packages or row['main_file'] != expected:
                errors.append(f"{manifest}: unknown skill or incorrect entry point for {skill_id}")
                continue
            main = packages[skill_id] / 'SKILL.md'
            if not main.is_file():
                continue
            front = main.read_text(encoding='utf-8').split('---', 2)
            if len(front) != 3:
                continue
            desc = re.search(r"(?m)^description:[ \t]*(.+)$", front[1])
            try:
                if desc and row['description'] != description_text(desc.group(1)):
                    errors.append(f"{manifest}: description differs for {skill_id}")
            except ValueError:
                continue  # entry point validation reports malformed metadata
            for field in ('version', 'maturity'):
                match = re.search(rf"(?m)^  {field}:[ \t]*(.+)$", front[1])
                if not match:
                    errors.append(f"{main}: missing metadata field {field}")
                elif row[field] != match.group(1).strip().strip('"'):
                    errors.append(f"{manifest}: {field} differs for {skill_id}")
    for skill_id in sorted(packages.keys() - seen):
        errors.append(f"{manifest}: missing {skill_id}")
    return errors



def inspect_catalog(root, directories):
    """Keep the human-readable catalog and published counts aligned with packages."""
    skills = root / 'skills'
    catalog = skills / 'README.md'
    if not catalog.is_file():
        return [f"{catalog}: missing"]
    errors = []
    content = catalog.read_text(encoding='utf-8')
    package_ids = {path.name for path in directories}
    for skill_id in sorted(package_ids):
        link = f"]({skill_id}/SKILL.md)"
        if link not in content:
            errors.append(f"{catalog}: missing catalog link for {skill_id}")
    listed = set(re.findall(r"\]\(([a-z0-9-]+)/SKILL\.md\)", content))
    for skill_id in sorted(listed - package_ids):
        errors.append(f"{catalog}: references unknown skill {skill_id}")

    count_checks = (
        (root / 'README.md', r"\*\*(\d+) independently installable beta skills\*\*"),
        (catalog, r"\*\*(\d+) independently installable beta skills\*\*"),
        (root / 'docs' / 'SKILLS_CATALOG.md', r"all (\d+) skill packages"),
    )
    expected = len(package_ids)
    for path, pattern in count_checks:
        if not path.is_file():
            errors.append(f"{path}: missing")
            continue
        match = re.search(pattern, path.read_text(encoding='utf-8'))
        if not match or int(match.group(1)) != expected:
            errors.append(f"{path}: published skill count must be {expected}")
    return errors

def inspect_skill(path):
    errors=[]
    main=path/'SKILL.md'
    if not main.is_file():
        return [f"{path}: missing SKILL.md"]
    text=main.read_text(encoding='utf-8')
    lines=text.splitlines()
    if not lines or lines[0] != '---' or '---' not in lines[1:]:
        return [f"{main}: missing YAML frontmatter"]
    end=lines.index('---',1)
    front='\n'.join(lines[1:end])
    name_match=re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$",front)
    desc_match=re.search(r"(?m)^description:\s*(.+)$",front)
    if not name_match:
        errors.append(f"{main}: missing valid name")
    elif name_match.group(1) != path.name or not NAME.fullmatch(name_match.group(1)) or len(name_match.group(1)) > 64:
        errors.append(f"{main}: name must be a <=64 character kebab-case directory match")
    try:
        description = description_text(desc_match.group(1)) if desc_match else ''
    except ValueError:
        description = ''
    if not description or len(description) > 1024:
        errors.append(f"{main}: description must contain 1–1024 characters")
    for href in re.findall(r"\]\(([^\s)]+)\)", '\n'.join(lines[end + 1:])):
        local = href.split('#', 1)[0]
        if local and ':' not in local and not (path / local).exists():
            errors.append(f"{main}: missing linked file {local}")
    if len(lines)>500:
        errors.append(f"{main}: exceeds 500 lines")
    eval_file=path/'evals'/'test-cases.md'
    if not eval_file.is_file():
        errors.append(f"{eval_file}: missing designed evaluation cases")
    else:
        eval_text=eval_file.read_text(encoding='utf-8')
        starts=list(re.finditer(r"(?m)^### Case \d+: .+$",eval_text))
        if len(starts)<2:
            errors.append(f"{eval_file}: include at least two meaningful cases")
        for i, match in enumerate(starts):
            stop=starts[i+1].start() if i+1<len(starts) else len(eval_text)
            case=eval_text[match.start():stop]
            has_prompt = '**Prompt:**' in case or '**Input/scenario:**' in case
            has_expected = '**Expected:**' in case or '**Expected behavior:**' in case
            activation = re.search(r"(?im)^\*\*Should activate:\*\* (yes|no)$", case)
            if not has_prompt or not has_expected:
                errors.append(f"{eval_file}: case {i+1} needs an input/prompt and an expected outcome")
            if not activation:
                errors.append(f"{eval_file}: case {i+1} must label expected activation as yes or no")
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
    for path in dirs: errors.extend(inspect_skill(path))
    if not dirs: errors.append('No skill packages found.')
    errors.extend(inspect_manifest(skills, dirs))
    errors.extend(inspect_catalog(root, dirs))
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
