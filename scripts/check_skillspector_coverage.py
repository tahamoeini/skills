#!/usr/bin/env python3
"""Independently enforce the expected collection inventory and scan scope.

The scanner's own risk-gate exit status remains authoritative; this check
only adds coverage/provenance requirements and never accepts risk findings.
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def validate(report, expected):
    if report.get("execution_successful") is not True:
        raise ValueError("Scanner execution unsuccessful")
    if report.get("analysis_completeness", {}).get("is_complete") is not True:
        raise ValueError("Incomplete aggregate analysis")
    if report.get("skills_omitted") != 0 or report.get("skills_output_omitted") != 0:
        raise ValueError("Scanner omitted skills or results")
    skills = report.get("skills", [])
    if report.get("skills_scanned") != len(expected) or report.get("skill_count") != len(expected):
        raise ValueError("Scanner count differs from collection inventory")
    if len(skills) != len(expected) or {s.get("name") for s in skills} != expected:
        raise ValueError("Scanner package identities differ from collection inventory")
    for skill in skills:
        if skill.get("execution_successful") is not True:
            raise ValueError(f"Failed scan for {skill['name']}")
        if skill.get("analysis_completeness", {}).get("is_complete") is not True:
            raise ValueError(f"Incomplete scan for {skill['name']}")
        metadata = skill.get("metadata", {})
        if metadata.get("llm_requested") is not False or metadata.get("skillspector_version") != "2.14.0":
            raise ValueError(f"Unexpected scanner scope or version for {skill['name']}")
        if skill.get("suppressed_count") != 0:
            raise ValueError(f"Suppression detected for {skill['name']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    expected = set(json.loads((ROOT / "skills/collection.json").read_text(encoding="utf-8"))["skills"])
    try:
        validate(json.loads(args.report.read_text(encoding="utf-8")), expected)
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        parser.exit(1, f"Invalid SkillSpector report: {exc}\n")
    print(f"Verified complete static scan coverage of {len(expected)} packages; risk gate unchanged.")


if __name__ == "__main__":
    main()
