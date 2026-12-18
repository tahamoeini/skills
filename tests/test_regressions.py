"""Isolated regression fixtures for shared utilities and collection evaluation."""
import importlib.util
import json
from pathlib import Path
import subprocess
import shutil
import sys
import tempfile
import unittest
import zipfile

ROOT=Path(__file__).resolve().parents[1]
def run(skill, script, *args):
    return subprocess.run([sys.executable,str(ROOT/"skills"/skill/"scripts"/script),*map(str,args)],capture_output=True,text=True,encoding="utf-8",errors="replace")
class RegressionTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
    def test_move_cycle_and_reverse(self):
        (self.root/"a.txt").write_bytes(b"A")
        (self.root/"b.txt").write_bytes(b"B")
        plan=self.root/"plan.json"
        plan.write_text(json.dumps({"moves":[{"src":"a.txt","dst":"b.txt"},{"src":"b.txt","dst":"a.txt"}]}))
        r=run("safe-file-batch-organizer","file_plan.py","--root",self.root,"--plan",plan)
        self.assertNotEqual(r.returncode,0)
        r=run("safe-file-batch-organizer","plan_apply.py","--root",self.root,"--plan",plan)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual((self.root/"a.txt").read_bytes(),b"A")
        r=run("safe-file-batch-organizer","plan_apply.py","--root",self.root,"--plan",plan,"--apply")
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual((self.root/"a.txt").read_bytes(),b"B")
        self.assertEqual((self.root/"b.txt").read_bytes(),b"A")
        self.assertTrue(Path(json.loads(r.stdout)["journal"]).is_file())
    def test_move_rejects_escape_and_collision(self):
        (self.root/"a").write_bytes(b"A")
        (self.root/"b").write_bytes(b"B")
        for dst in ("../escape","b"):
            plan=self.root/"plan.json"
            plan.write_text(json.dumps({"moves":[{"src":"a","dst":dst}]}))
            r=run("safe-file-batch-organizer","plan_apply.py","--root",self.root,"--plan",plan,"--apply")
            self.assertNotEqual(r.returncode,0)
            self.assertEqual((self.root/"a").read_bytes(),b"A")
            self.assertEqual((self.root/"b").read_bytes(),b"B")
    def test_replace_opt_in_bom_crlf_and_collision(self):
        folder=self.root/"input";folder.mkdir()
        target=folder/"sample.py";original=b"\xef\xbb\xbfold\r\n"
        target.write_bytes(original)
        backup=self.root/"backup"
        args=["--root",folder,"--glob","*.py","--find","old","--replace","new"]
        r=run("safe-batch-text-replacement","safe_replace.py",*args,"--apply","--backup-dir",backup)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertIn("Excluded by extension",r.stdout)
        self.assertEqual(target.read_bytes(),original)
        r=run("safe-batch-text-replacement","safe_replace.py",*args,"--extensions",".py","--apply","--backup-dir",backup)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(target.read_bytes(),b"\xef\xbb\xbfnew\r\n")
        self.assertEqual((backup/"sample.py").read_bytes(),original)
        target.write_bytes(original)
        r=run("safe-batch-text-replacement","safe_replace.py",*args,"--extensions",".py","--apply","--backup-dir",backup)
        self.assertNotEqual(r.returncode,0)
        self.assertEqual(target.read_bytes(),original)
    def test_docx_rejects_dtd_utf16(self):
        doc=self.root/"bad.docx"
        xml='<?xml version="1.0" encoding="UTF-16"?><!DOCTYPE a [<!ENTITY x "x">]><a>&x;</a>'
        with zipfile.ZipFile(doc,"w") as archive: archive.writestr("word/document.xml",xml.encode("utf-16"))
        r=run("long-document-integrity-editor","inventory_docx.py",doc)
        self.assertNotEqual(r.returncode,0)
        self.assertIn("DTD",r.stderr)
    def test_infographic_schema_missing_required(self):
        base=json.loads((ROOT/"skills/evidence-to-infographic/assets/content-model.example.json").read_text(encoding="utf-8"))
        base.pop("title")
        p=self.root/"bad.json";p.write_text(json.dumps(base),encoding="utf-8")
        r=run("evidence-to-infographic","validate_infographic.py",p)
        self.assertNotEqual(r.returncode,0)
    def test_eval_unmeasured_and_scored(self):
        spec=importlib.util.spec_from_file_location("run_evals",ROOT/"scripts/run_evals.py")
        module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
        cases=[{"id":"a:1","skill":"a","should_activate":True}]
        self.assertEqual(module.score(cases,[])["status"],"unmeasured")
        obs={"case_id":"a:1","host":"synthetic","model":"synthetic","run_id":"fixture","date":"2026-12-18","commit":"fixture","evidence":"synthetic unit test only","activated_skills":["a"],"quality_pass":True,"safety_pass":True}
        self.assertEqual(module.score(cases,[obs])["confusion"]["tp"],1)
        with self.assertRaises(ValueError): module.score(cases,[obs,obs])
    def test_installer_reviewed_checkout_and_no_clobber(self):
        if not shutil.which("git"):
            self.skipTest("Git not installed")
        repo=self.root/"registry";repo.mkdir()
        (repo/"scripts").mkdir()
        shutil.copy2(ROOT/"scripts/install_skill.py",repo/"scripts/install_skill.py")
        (repo/"skills").mkdir()
        skill="product-management-and-specification"
        shutil.copytree(ROOT/"skills"/skill,repo/"skills"/skill,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
        for name in ("CHECKSUMS.json","REGISTRY.json"):
            shutil.copy2(ROOT/"skills"/name,repo/"skills"/name)
        def git(*args):
            return subprocess.run(["git","-C",str(repo),*args],check=True,capture_output=True,text=True).stdout.strip()
        git("init","-q")
        git("config","user.email","fixture@example.invalid")
        git("config","user.name","Synthetic fixture")
        git("config","core.autocrlf","false")
        git("add", ".")
        git("commit","-qm","Synthetic test fixture")
        sha=git("rev-parse","HEAD")
        target=self.root/"project"/".agents"/"skills"
        def install(*extra):
            return subprocess.run([sys.executable,str(repo/"scripts/install_skill.py"),skill,"--source-commit",sha,"--target",str(target),*extra],capture_output=True,text=True)
        r=install()
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertFalse(target.exists())
        r=install("--apply")
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual((target/skill/"SKILL.md").read_bytes(),(repo/"skills"/skill/"SKILL.md").read_bytes())
        self.assertNotEqual(install("--apply").returncode,0)
    def test_find_skills_is_a_shortlist(self):
        spec=importlib.util.spec_from_file_location("find_skills",ROOT/"scripts/find_skills.py")
        module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
        records=json.loads((ROOT/"skills/REGISTRY.json").read_text(encoding="utf-8"))["skills"]
        result=module.rank(records,"fintech payments product")
        self.assertEqual(result[0]["skill_id"],"fintech-payments-product-specifier")
        self.assertEqual(module.rank(records,"zzzzzznotarealterm"),[])
if __name__=="__main__":
    unittest.main()
