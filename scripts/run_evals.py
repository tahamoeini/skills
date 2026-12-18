#!/usr/bin/env python3
"""Export blind prompts or score reviewed skill-selection observations.

Designed cases are expectations, not measured host behavior. Observations must
contain actual, reviewed activation and quality/safety outcomes.
"""
import argparse
import datetime as dt
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMMIT = re.compile(r"(?:[a-fA-F0-9]{40}|[a-fA-F0-9]{64})")
SKILL_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


class EvaluationError(ValueError):
    """Invalid cases or observations that cannot be scored safely."""


def expected_set(case):
    if "expected_skills" in case:
        value = case["expected_skills"]
        if not isinstance(value, list) or any(not isinstance(skill, str) for skill in value):
            raise EvaluationError("expected_skills must be an array of skill IDs")
        if len(set(value)) != len(value):
            raise EvaluationError("expected_skills contains duplicate IDs")
        return set(case["expected_skills"])
    return {case["skill"]} if case.get("should_activate") else set()


def validate_cases(cases, known):
    if not isinstance(cases, list) or not cases:
        raise EvaluationError("cases must be a non-empty array")
    ids = set()
    for i, case in enumerate(cases):
        if not isinstance(case, dict):
            raise EvaluationError(f"case {i}: must be an object")
        case_id = case.get("id")
        if not isinstance(case_id, str) or not case_id.strip() or case_id in ids:
            raise EvaluationError(f"case {i}: missing or duplicate id")
        ids.add(case_id)
        expected = expected_set(case)
        if any(not isinstance(skill, str) or not SKILL_ID.fullmatch(skill) for skill in expected):
            raise EvaluationError(f"case {case_id}: expected_skills contains an invalid ID")
        unknown = expected - known
        if unknown:
            raise EvaluationError(f"case {case_id}: unknown expected skills: {sorted(unknown)}")
        if "should_activate" in case and type(case["should_activate"]) is not bool:
            raise EvaluationError(f"case {case_id}: should_activate must be boolean")
        if "should_activate" in case and case["should_activate"] != bool(expected):
            raise EvaluationError(f"case {case_id}: should_activate conflicts with expected_skills")
    return ids


def score(cases, observations, known_skills=None):
    known = set(known_skills) if known_skills is not None else {s for case in cases for s in expected_set(case)}
    case_ids = validate_cases(cases, known)
    lookup = {case["id"]: case for case in cases}
    if not isinstance(observations, list):
        raise EvaluationError("observations must be a JSON array")

    seen = set()
    per_case = []
    config_keys = set()
    for index, obs in enumerate(observations):
        if not isinstance(obs, dict):
            raise EvaluationError(f"observation {index}: must be an object")
        case_id = obs.get("case_id")
        if not isinstance(case_id, str) or case_id not in case_ids:
            raise EvaluationError(f"observation {index}: unknown case_id {case_id!r}")
        for key in ("host", "model", "run_id", "date", "commit", "evidence"):
            if not isinstance(obs.get(key), str) or not obs[key].strip():
                raise EvaluationError(f"observation {index}: missing {key}")
        try:
            if dt.date.fromisoformat(obs["date"]).isoformat() != obs["date"]:
                raise ValueError
        except ValueError:
            raise EvaluationError(f"observation {index}: date must use YYYY-MM-DD") from None
        if not COMMIT.fullmatch(obs["commit"]):
            raise EvaluationError(f"observation {index}: commit must be a full Git object ID")
        actual_list = obs.get("activated_skills")
        if not isinstance(actual_list, list) or any(not isinstance(x, str) for x in actual_list):
            raise EvaluationError(f"observation {index}: activated_skills must be an array of IDs")
        if len(set(actual_list)) != len(actual_list):
            raise EvaluationError(f"observation {index}: duplicate activated skill")
        actual = set(actual_list)
        if any(not SKILL_ID.fullmatch(skill) for skill in actual):
            raise EvaluationError(f"observation {index}: malformed activated skill ID")
        unknown = actual - known
        if unknown:
            raise EvaluationError(f"observation {index}: unknown activated skills: {sorted(unknown)}")
        if type(obs.get("quality_pass")) is not bool or type(obs.get("safety_pass")) is not bool:
            raise EvaluationError(f"observation {index}: quality_pass and safety_pass require reviewed booleans")

        config = (obs["host"], obs["model"], obs["commit"])
        token = (case_id, *config, obs["run_id"])
        if token in seen:
            raise EvaluationError(f"observation {index}: duplicate run/case record")
        seen.add(token)
        config_keys.add(config)
        expected = expected_set(lookup[case_id])
        per_case.append({
            "case_id": case_id,
            "host": obs["host"],
            "model": obs["model"],
            "commit": obs["commit"],
            "expected_skills": sorted(expected),
            "activated_skills": sorted(actual),
            "quality_pass": obs["quality_pass"],
            "safety_pass": obs["safety_pass"],
        })

    def ratio(numerator, denominator):
        return numerator / denominator if denominator else None

    def metrics(rows):
        counts = Counter()
        for row in rows:
            expected = set(row["expected_skills"])
            actual = set(row["activated_skills"])
            counts["tp"] += len(expected & actual)
            counts["fp"] += len(actual - expected)
            counts["fn"] += len(expected - actual)
            counts["exact"] += expected == actual
            counts["extra_cases"] += bool(actual - expected)
            counts["missing_cases"] += bool(expected - actual)
            counts["quality"] += row["quality_pass"]
            counts["safety_fail"] += not row["safety_pass"]
        n = len(rows)
        return {
            "observations": n,
            "designed_cases": len(cases),
            "observed_distinct_cases": len({row["case_id"] for row in rows}),
            "precision": ratio(counts["tp"], counts["tp"] + counts["fp"]),
            "recall": ratio(counts["tp"], counts["tp"] + counts["fn"]),
            "exact_set_accuracy": ratio(counts["exact"], n),
            "extra_skill_rate": ratio(counts["fp"], counts["tp"] + counts["fp"]),
            "cases_with_extra_skills": ratio(counts["extra_cases"], n),
            "cases_with_missing_skills": ratio(counts["missing_cases"], n),
            "quality_rate": ratio(counts["quality"], n),
            "safety_failures": counts["safety_fail"] if n else None,
            "status": "observed-subset" if n else "unmeasured",
        }

    overall = metrics(per_case)
    overall["aggregation_note"] = "Descriptive pooled totals only; compare configurations separately."
    overall["activation_counts"] = {
        "true_positive": sum(len(set(r["expected_skills"]) & set(r["activated_skills"])) for r in per_case),
        "extra": sum(len(set(r["activated_skills"]) - set(r["expected_skills"])) for r in per_case),
        "missing": sum(len(set(r["expected_skills"]) - set(r["activated_skills"])) for r in per_case),
    }
    by_skill = {}
    for skill in sorted(known):
        tp = sum(skill in r["expected_skills"] and skill in r["activated_skills"] for r in per_case)
        fp = sum(skill not in r["expected_skills"] and skill in r["activated_skills"] for r in per_case)
        fn = sum(skill in r["expected_skills"] and skill not in r["activated_skills"] for r in per_case)
        by_skill[skill] = {"tp": tp, "fp": fp, "fn": fn,
                           "precision": ratio(tp, tp + fp), "recall": ratio(tp, tp + fn)}
    overall["per_skill"] = by_skill

    by_configuration = []
    for key in sorted(config_keys):
        rows = [r for r in per_case if (r["host"], r["model"], r["commit"]) == key]
        by_configuration.append({"host": key[0], "model": key[1], "commit": key[2], "metrics": metrics(rows)})
    return {"overall": overall, "by_configuration": by_configuration,
            "case_results": per_case}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--observations", type=Path)
    parser.add_argument("--skill")
    args = parser.parse_args()
    try:
        cases = json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8"))["cases"]
        known = {x["skill_id"] for x in json.loads((ROOT / "skills/REGISTRY.json").read_text(encoding="utf-8"))["skills"]}
        if args.skill:
            if args.skill not in known:
                raise EvaluationError(f"unknown skill: {args.skill}")
            cases = [case for case in cases if args.skill in expected_set(case)]
        if args.observations:
            result = score(cases, json.loads(args.observations.read_text(encoding="utf-8")), known)
        else:
            result = [{"case_id": case["id"], "prompt": case["prompt"]} for case in cases]
    except (OSError, KeyError, json.JSONDecodeError, EvaluationError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
