#!/usr/bin/env python3
"""Validate a simple, source-traceable infographic content JSON file."""
import argparse, json, sys, math
from jsonschema import Draft202012Validator
from pathlib import Path

def validate(data):
    schema = json.loads((Path(__file__).resolve().parents[1] / "assets/content-model.schema.json").read_text(encoding="utf-8"))
    errors = [f"Schema {list(e.absolute_path)}: {e.message}" for e in Draft202012Validator(schema).iter_errors(data)]
    warnings = []
    if errors: return errors, warnings
    if not isinstance(data, dict):
        return ["Top-level JSON value must be an object."], warnings
    for key in ("title", "purpose", "sections", "sources"):
        if key not in data:
            errors.append(f"Missing required field: {key}")
    if not isinstance(data.get("title"), str) or not data.get("title", "").strip():
        errors.append("title must be a non-empty string.")
    if not isinstance(data.get("purpose"), str) or not data.get("purpose", "").strip():
        errors.append("purpose must be a non-empty string.")
    if not isinstance(data.get("sections"), list) or not data.get("sections"):
        errors.append("sections must be a non-empty array.")
    if not isinstance(data.get("sources"), list):
        errors.append("sources must be an array.")
    source_ids = set()
    for i, source in enumerate(data.get("sources", []) if isinstance(data.get("sources"), list) else []):
        if not isinstance(source, dict):
            errors.append(f"sources[{i}] must be an object.")
            continue
        sid = source.get("id")
        if not isinstance(sid, str) or not sid.strip():
            errors.append(f"sources[{i}] needs a non-empty id.")
        elif sid in source_ids:
            errors.append(f"Duplicate source id: {sid}")
        else:
            source_ids.add(sid)
    for i, section in enumerate(data.get("sections", []) if isinstance(data.get("sections"), list) else []):
        if not isinstance(section, dict):
            errors.append(f"sections[{i}] must be an object.")
            continue
        if not str(section.get("heading", "")).strip():
            errors.append(f"sections[{i}] needs a heading.")
        claims = section.get("claims", [])
        if not isinstance(claims, list):
            errors.append(f"sections[{i}].claims must be an array.")
            continue
        for j, claim in enumerate(claims):
            if not isinstance(claim, dict):
                errors.append(f"sections[{i}].claims[{j}] must be an object.")
                continue
            if not str(claim.get("text", "")).strip():
                errors.append(f"sections[{i}].claims[{j}] needs claim text.")
            refs = claim.get("source_ids", [])
            if not isinstance(refs, list):
                errors.append(f"sections[{i}].claims[{j}].source_ids must be an array.")
            else:
                for ref in refs:
                    if not isinstance(ref, str) or ref not in source_ids:
                        errors.append(f"Unknown source id {ref!r} used by sections[{i}].claims[{j}].")
                if not refs and claim.get("status") not in ("user-provided", "estimate", "unverified"):
                    warnings.append(f"Claim without source_ids: sections[{i}].claims[{j}]")
    charts = data.get("charts", [])
    if not isinstance(charts, list):
        errors.append("charts must be an array when provided.")
        charts = []
    for i, chart in enumerate(charts):
        if not isinstance(chart, dict):
            errors.append(f"charts[{i}] must be an object.")
            continue
        if not str(chart.get("unit", "")).strip():
            warnings.append(f"charts[{i}] has no unit; confirm whether a unit is needed.")
        points = chart.get("data", [])
        if not isinstance(points, list):
            errors.append(f"charts[{i}].data must be an array.")
            continue
        for j, point in enumerate(points):
            if not isinstance(point, dict) or not isinstance(point.get("value"), (int, float)) or isinstance(point.get("value"), bool) or not math.isfinite(point["value"]):
                errors.append(f"charts[{i}].data[{j}] must contain a numeric value.")
    return errors, warnings

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("json_file", type=Path)
    args = p.parse_args()
    try:
        data = json.loads(args.json_file.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"ERROR: Cannot read JSON: {exc}", file=sys.stderr)
        return 2
    errors, warnings = validate(data)
    for item in errors: print("ERROR:", item)
    for item in warnings: print("WARNING:", item)
    if errors:
        print(f"Validation failed: {len(errors)} error(s), {len(warnings)} warning(s).")
        return 1
    print(f"Validation passed: {len(warnings)} warning(s).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
