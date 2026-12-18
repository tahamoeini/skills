"""Isolated regression fixtures for shared utilities and collection evaluation."""
import importlib.util
from contextlib import redirect_stderr, redirect_stdout
import json
import io
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
import zipfile
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]


def run(skill, script, *args):
    return subprocess.run(
        [sys.executable, str(ROOT / "skills" / skill / "scripts" / script), *map(str, args)],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )


class RegressionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def test_move_cycle_and_reverse(self):
        (self.root / "a.txt").write_bytes(b"A")
        (self.root / "b.txt").write_bytes(b"B")
        plan = self.root / "plan.json"
        plan.write_text(json.dumps({"moves": [{"src": "a.txt", "dst": "b.txt"}, {"src": "b.txt", "dst": "a.txt"}]}))
        r = run("safe-file-batch-organizer", "file_plan.py", "--root", self.root, "--plan", plan)
        self.assertNotEqual(r.returncode, 0)
        r = run("safe-file-batch-organizer", "plan_apply.py", "--root", self.root, "--plan", plan)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual((self.root / "a.txt").read_bytes(), b"A")
        r = run("safe-file-batch-organizer", "plan_apply.py", "--root", self.root, "--plan", plan, "--apply")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual((self.root / "a.txt").read_bytes(), b"B")
        self.assertEqual((self.root / "b.txt").read_bytes(), b"A")
        self.assertTrue(Path(json.loads(r.stdout)["journal"]).is_file())

    def test_move_rejects_escape_and_collision(self):
        (self.root / "a").write_bytes(b"A")
        (self.root / "b").write_bytes(b"B")
        for dst in ("../escape", "b"):
            plan = self.root / "plan.json"
            plan.write_text(json.dumps({"moves": [{"src": "a", "dst": dst}]}))
            r = run("safe-file-batch-organizer", "plan_apply.py", "--root", self.root, "--plan", plan, "--apply")
            self.assertNotEqual(r.returncode, 0)
            self.assertEqual((self.root / "a").read_bytes(), b"A")
            self.assertEqual((self.root / "b").read_bytes(), b"B")

    def test_move_planner_does_not_infer_cross_device_from_st_dev(self):
        for skill in ("safe-file-batch-organizer", "safe-batch-file-text-automator"):
            scripts = ROOT / "skills" / skill / "scripts"
            sys.path.insert(0, str(scripts))
            self.addCleanup(lambda path=str(scripts): sys.path.remove(path) if path in sys.path else None)
            spec = importlib.util.spec_from_file_location(f"{skill.replace('-', '_')}_overlay_regression", scripts / "plan_apply.py")
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            source = self.root / f"{skill}.source.txt"
            destination = self.root / f"{skill}.destination.txt"
            source.write_text("overlay regression fixture", encoding="utf-8")
            real_stat = module.os.stat

            def report_different_device(path, *args, **kwargs):
                result = real_stat(path, *args, **kwargs)
                if isinstance(path, (str, bytes, Path)) and Path(path).name.startswith(".move-stage-") and stat.S_ISDIR(result.st_mode):
                    fields = list(result)
                    fields[2] = result.st_dev + 12345
                    return module.os.stat_result(fields)
                return result

            # Simulate misleading device metadata while the actual hard-link
            # operation remains on the same filesystem.
            with mock.patch("os.stat", side_effect=report_different_device):
                result = module.apply(self.root, [(source, destination)])
            self.assertEqual(result, 0)
            self.assertFalse(source.exists())
            self.assertEqual(destination.read_text(encoding="utf-8"), "overlay regression fixture")

    def test_replace_opt_in_bom_crlf_and_collision(self):
        folder = self.root / "input"
        folder.mkdir()
        target = folder / "sample.py"
        original = b"\xef\xbb\xbfold\r\n"
        target.write_bytes(original)
        backup = self.root / "backup"
        args = ["--root", folder, "--glob", "*.py", "--find", "old", "--replace", "new"]
        r = run("safe-batch-text-replacement", "safe_replace.py", *args, "--apply", "--backup-dir", backup)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Excluded by extension", r.stdout)
        self.assertEqual(target.read_bytes(), original)
        r = run("safe-batch-text-replacement", "safe_replace.py", *args, "--extensions", ".py", "--apply", "--backup-dir", backup)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(target.read_bytes(), b"\xef\xbb\xbfnew\r\n")
        self.assertEqual((backup / "sample.py").read_bytes(), original)
        target.write_bytes(original)
        r = run("safe-batch-text-replacement", "safe_replace.py", *args, "--extensions", ".py", "--apply", "--backup-dir", backup)
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(target.read_bytes(), original)

    def test_docx_rejects_dtd_utf16(self):
        doc = self.root / "bad.docx"
        xml = '<?xml version="1.0" encoding="UTF-16"?><!DOCTYPE a [<!ENTITY x "x">]><a>&x;</a>'
        with zipfile.ZipFile(doc, "w") as archive:
            archive.writestr("word/document.xml", xml.encode("utf-16"))
        r = run("long-document-integrity-editor", "inventory_docx.py", doc)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("DTD", r.stderr)

    def test_infographic_schema_missing_required(self):
        base = json.loads((ROOT / "skills/evidence-to-infographic/assets/content-model.example.json").read_text(encoding="utf-8"))
        base.pop("title")
        p = self.root / "bad.json"
        p.write_text(json.dumps(base), encoding="utf-8")
        r = run("evidence-to-infographic", "validate_infographic.py", p)
        self.assertNotEqual(r.returncode, 0)

    def load_evaluator(self, name):
        spec = importlib.util.spec_from_file_location(name, ROOT / "scripts/run_evals.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def test_eval_unmeasured_and_scored(self):
        module = self.load_evaluator("run_evals_single")
        cases = [{"id": "a:1", "skill": "a", "should_activate": True}]
        empty = module.score(cases, [], {"a"})
        self.assertEqual(empty["overall"]["status"], "unmeasured")
        self.assertIsNone(empty["overall"]["precision"])
        obs = {"case_id": "a:1", "host": "synthetic", "model": "synthetic", "run_id": "fixture", "date": "2026-12-18", "commit": "a" * 40, "evidence": "synthetic unit test only", "activated_skills": ["a"], "quality_pass": True, "safety_pass": True}
        result = module.score(cases, [obs], {"a"})
        self.assertEqual(result["overall"]["activation_counts"]["true_positive"], 1)
        self.assertEqual(result["by_configuration"][0]["metrics"]["exact_set_accuracy"], 1)
        with self.assertRaisesRegex(module.EvaluationError, "duplicate run/case"):
            module.score(cases, [obs, obs], {"a"})

    def test_eval_scores_required_sets_without_pooling_configurations(self):
        module = self.load_evaluator("run_evals_multi")
        cases = [{"id": "routing:multi", "expected_skills": ["a", "b"]}, {"id": "routing:single", "expected_skills": ["c"]}]

        def observation(case, host, model, run_id, activated):
            return {"case_id": case, "host": host, "model": model, "run_id": run_id, "date": "2026-12-18", "commit": "b" * 40, "evidence": "redacted trace ref", "activated_skills": activated, "quality_pass": True, "safety_pass": True}

        rows = [observation("routing:multi", "host-a", "model-a", "1", ["a", "c"]), observation("routing:single", "host-a", "model-a", "1", ["c"]), observation("routing:multi", "host-b", "model-b", "1", ["b"])]
        result = module.score(cases, rows, {"a", "b", "c"})
        self.assertEqual(result["overall"]["activation_counts"], {"true_positive": 3, "extra": 1, "missing": 2})
        self.assertEqual([x["metrics"]["observations"] for x in result["by_configuration"]], [2, 1])
        self.assertEqual(result["by_configuration"][0]["metrics"]["exact_set_accuracy"], 0.5)
        self.assertEqual(result["by_configuration"][1]["metrics"]["exact_set_accuracy"], 0.0)
        with self.assertRaisesRegex(module.EvaluationError, "unknown activated skills"):
            module.score(cases, [observation("routing:multi", "host-a", "model-a", "2", ["not-a-skill"])], {"a", "b", "c"})

    def test_installer_reviewed_checkout_and_no_clobber(self):
        if not shutil.which("git"):
            self.skipTest("Git not installed")
        repo = self.root / "registry"
        repo.mkdir()
        (repo / "scripts").mkdir()
        shutil.copy2(ROOT / "scripts/install_skill.py", repo / "scripts/install_skill.py")
        (repo / "skills").mkdir()
        skill = "product-management-and-specification"
        second_skill = "business-analysis-and-requirements"
        for package in (skill, second_skill):
            shutil.copytree(ROOT / "skills" / package, repo / "skills" / package, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        for name in ("CHECKSUMS.json", "REGISTRY.json"):
            shutil.copy2(ROOT / "skills" / name, repo / "skills" / name)

        def git(*args):
            return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()

        git("init", "-q")
        git("config", "user.email", "fixture@example.invalid")
        git("config", "user.name", "Synthetic fixture")
        git("config", "core.autocrlf", "false")
        git("add", ".")
        git("commit", "-qm", "Synthetic test fixture")
        sha = git("rev-parse", "HEAD")
        target = self.root / "project" / ".agents" / "skills"
        target.parent.mkdir(parents=True)
        alias = self.root / "project-alias"
        try:
            alias.symlink_to(target.parent.parent, target_is_directory=True)
        except (OSError, NotImplementedError):
            alias = None

        def install(to=target, *extra):
            return subprocess.run([sys.executable, str(repo / "scripts/install_skill.py"), skill, "--source-commit", sha, "--target", str(to), *extra], capture_output=True, text=True)

        r = install()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertFalse(target.exists())
        if alias is not None:
            aliased = install(alias / ".agents" / "skills")
            self.assertEqual(aliased.returncode, 0, aliased.stderr)
            self.assertEqual(Path(json.loads(aliased.stdout)["target"]).resolve(), target.resolve())
        r = install(target, "--apply")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual((target / skill / "SKILL.md").read_bytes(), (repo / "skills" / skill / "SKILL.md").read_bytes())
        self.assertTrue(Path(json.loads(r.stdout)["manifest"]).is_file())
        self.assertNotEqual(install(target, "--apply").returncode, 0)
        direct_real=self.root/"project"/"real-install-target"
        direct_real.mkdir()
        direct_link=self.root/"project"/"linked-install-target"
        try:
            direct_link.symlink_to(direct_real,target_is_directory=True)
        except (OSError,NotImplementedError):
            direct_link=None
        if direct_link is not None:
            rejected=install(direct_link)
            self.assertNotEqual(rejected.returncode,0)
            self.assertIn("destination itself is a symlink",rejected.stderr)

        install_spec=importlib.util.spec_from_file_location("installer_transaction",repo/"scripts/install_skill.py")
        installer=importlib.util.module_from_spec(install_spec);install_spec.loader.exec_module(installer)
        shutil.rmtree(repo/"scripts"/"__pycache__",ignore_errors=True)
        if direct_link is not None:
            unsafe_root=self.root/"project"/"controlled-root";unsafe_root.mkdir()
            outside=self.root/"outside";outside.mkdir()
            unsafe_link=unsafe_root/"linked";unsafe_link.symlink_to(outside,target_is_directory=True)
            with self.assertRaisesRegex(ValueError,"contains a symlink"):
                installer.assert_destination_path(unsafe_link/"written.txt",unsafe_root)
        transaction_target=self.root/"transaction"/".agents"/"skills"
        real_copy=installer.copy_tree_exclusive
        def fail_second_publish(source,destination,target_root):
            if destination==(transaction_target/second_skill).resolve():
                raise OSError("injected second-package publish failure")
            return real_copy(source,destination,target_root)
        stdout=io.StringIO();stderr=io.StringIO()
        argv=[str(repo/"scripts/install_skill.py"),skill,second_skill,"--source-commit",sha,"--target",str(transaction_target),"--apply"]
        with mock.patch.object(installer,"copy_tree_exclusive",side_effect=fail_second_publish),mock.patch.object(sys,"argv",argv),redirect_stdout(stdout),redirect_stderr(stderr):
            result_code=installer.main()
        self.assertNotEqual(result_code,0)
        self.assertFalse((transaction_target/skill).exists())
        self.assertFalse((transaction_target/second_skill).exists())
        self.assertIn("rolled back packages",stderr.getvalue())
        self.assertTrue(any(p.name.startswith(".taha-skill-stage-") for p in transaction_target.iterdir()))

    def test_find_skills_is_a_shortlist(self):
        spec = importlib.util.spec_from_file_location("find_skills", ROOT / "scripts/find_skills.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        records = json.loads((ROOT / "skills/REGISTRY.json").read_text(encoding="utf-8"))["skills"]
        result = module.rank(records, "fintech payments product")
        self.assertEqual(result[0]["skill_id"], "fintech-payments-product-specifier")
        self.assertEqual(module.rank(records, "zzzzzznotarealterm"), [])
        synthetic = {"skill_id": "example-skill", "description": "A plain example", "category": "Examples", "version": "1.0.0", "tags": ["xylophone"], "synonyms": [], "tool_terms": [], "related_skills": []}
        self.assertEqual(module.rank([synthetic], "xylophone")[0]["matched_terms"]["tags"], ["xylophone"])
        tool_record = {**synthetic, "skill_id": "agent-builder", "tags": [], "tool_terms": ["MCP server"]}
        self.assertEqual(module.rank([tool_record], "MCP", intent="tool")[0]["skill_id"], "agent-builder")
        legacy_record = {**synthetic, "aliases": ["old-workflow-skill"]}
        self.assertEqual(module.rank([legacy_record], "old-workflow-skill")[0]["skill_id"], "example-skill")

    def test_dependency_constraints_and_vba_line_endings_are_portable(self):
        result=subprocess.run([sys.executable,str(ROOT/"scripts/check_dependencies.py")],capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)
        vba=(ROOT/"skills/persian-document-formatter-qa/scripts/word_formatters.bas").read_bytes()
        self.assertIn(b"\r\n",vba)
        self.assertNotIn(b"\n",vba.replace(b"\r\n",b""))

    def test_checksum_drift_explains_each_file(self):
        spec=importlib.util.spec_from_file_location("build_catalog_drift",ROOT/"scripts/build_catalog.py")
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);(root/"skills").mkdir()
            (root/"skills/CHECKSUMS.json").write_text(json.dumps({"packages":{"example":{"a.txt":"old"}}}),encoding="utf-8")
            errors=module.check_checksum_drift(root,{"example":{"a.txt":"new","b.txt":"added"}})
        self.assertEqual(len(errors),2)
        self.assertTrue(any("example/a.txt" in line and "content changed" in line for line in errors))
        self.assertTrue(any("example/b.txt" in line and "added" in line for line in errors))


if __name__ == "__main__":
    unittest.main()
