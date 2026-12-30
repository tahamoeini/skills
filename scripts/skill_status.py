#!/usr/bin/env python3
"""Read-only per-package provenance and evidence snapshot for a clean Git checkout."""
import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args], text=True).strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    if git("status", "--porcelain"):
        parser.error("use a clean, pinned checkout; dirty provenance is ambiguous")
    if git("rev-parse", "--is-shallow-repository") == "true":
        parser.error("complete Git history required for path provenance")
    revision = git("rev-parse", "HEAD")
    records = json.loads((ROOT / "skills/REGISTRY.json").read_text(encoding="utf-8"))["skills"]
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["skill_id", "version", "maturity", "source_revision", "last_package_commit",
                     "last_package_commit_date", "license", "required_tools", "network_access",
                     "tested_agent_hosts", "last_evaluated", "evidence_gap"])
    for record in sorted(records, key=lambda r: r["skill_id"]):
        path = "skills/" + record["skill_id"]
        latest = git("log", "-1", "--format=%H%n%cI", revision, "--", path).splitlines()
        if len(latest) != 2:
            parser.error("package history unavailable: " + path)
        # The registry currently has no reviewed host-specific observation records.
        # Do not infer activation from CI or from last_evaluated alone.
        writer.writerow([record["skill_id"], record["version"], record["maturity"], revision,
                         *latest, "MIT", "; ".join(record["required_tools"]), record["network_access"],
                         "unverified", record.get("last_evaluated") or "unverified",
                         "Native host activation and outcome evidence not established by this report"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
