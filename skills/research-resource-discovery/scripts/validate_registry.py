#!/usr/bin/env python3
"""Validate the Atlas Research source registry without making network requests."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List
from urllib.parse import urlparse

DEFAULT_REGISTRY = Path(__file__).resolve().parents[1] / "references" / "source-registry.json"
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
CATEGORIES = {'company-registry', 'biomedical-index', 'company-filings', 'institutional-library', 'open-access-aggregator', 'researcher-identity', 'business-and-economics-research', 'standards-and-technical', 'regional-academic', 'dataset-repository', 'government-data', 'thesis-repository', 'citation-index', 'clinical-trial-registry', 'library-catalog', 'research-repository', 'scholarly-library', 'official-data', 'business-analyst', 'research-infrastructure-registry', 'subject-index', 'regional-scholarly', 'business-practitioner', 'organization-identity', 'digital-library', 'open-access-resolver', 'scholarly-index', 'subject-repository', 'working-paper-repository', 'book-catalog', 'research-output-repository', 'scholarly-and-patent-index', 'preprint-repository', 'open-access-books', 'web-search', 'open-access-directory', 'patent-search', 'institutional-repository', 'scholarly-search', 'book-discovery', 'open-access-repository', 'scholarly-graph', 'scholarly-and-research-intelligence', 'repository-directory', 'doi-metadata', 'business-and-policy'}
REQUIRED = {"id", "name", "category", "url", "access", "automation", "resource_types", "notes", "status"}


def validate_registry(payload: Dict[str, Any]) -> List[str]:
    errors: List[str] = []
    if not isinstance(payload, dict):
        return ["Registry root must be a JSON object."]
    if not isinstance(payload.get("schema_version"), str):
        errors.append("schema_version must be a string.")
    sources = payload.get("sources")
    if not isinstance(sources, list):
        return errors + ["sources must be an array."]
    seen_ids = set()
    for index, source in enumerate(sources):
        label = "sources[" + str(index) + "]"
        if not isinstance(source, dict):
            errors.append(label + " must be an object.")
            continue
        missing = REQUIRED - set(source)
        if missing:
            errors.append(label + " missing fields: " + ", ".join(sorted(missing)))
            continue
        source_id = source.get("id")
        if not isinstance(source_id, str) or not SLUG.fullmatch(source_id):
            errors.append(label + " id must be a lowercase kebab-case string.")
        elif source_id in seen_ids:
            errors.append("Duplicate source id: " + source_id)
        else:
            seen_ids.add(source_id)
        for key in ("name", "category", "access", "automation", "notes"):
            if not isinstance(source.get(key), str) or not source[key].strip():
                errors.append(label + " " + key + " must be a non-empty string.")
        if source.get("category") not in CATEGORIES:
            errors.append(label + " uses an unknown category.")
        if source.get("last_verified") is not None:
            from datetime import date
            try: date.fromisoformat(source["last_verified"])
            except (TypeError, ValueError): errors.append(label + " last_verified must be ISO date or null.")
        for key in ("url", "api_docs"):
            value = source.get(key)
            if value is None and key == "api_docs":
                continue
            parsed = urlparse(str(value))
            if parsed.scheme != "https" or not parsed.netloc:
                errors.append(label + " " + key + " must be an HTTPS URL.")
        if not isinstance(source.get("resource_types"), list) or not source["resource_types"]:
            errors.append(label + " resource_types must be a non-empty array.")
        if source.get("status") not in {"candidate", "primary-docs-checked"}:
            errors.append(label + " status must be candidate or primary-docs-checked.")
    if len(sources) < 20:
        errors.append("Registry contains fewer than 20 source entries; review whether the seed list is incomplete.")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("registry", nargs="?", default=str(DEFAULT_REGISTRY), help="Registry JSON path")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable validation result")
    args = parser.parse_args()
    try:
        payload = json.loads(Path(args.registry).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print("Unable to read registry: " + str(exc), file=sys.stderr)
        return 2
    errors = validate_registry(payload)
    result = {
        "valid": not errors,
        "source_count": len(payload.get("sources", [])) if isinstance(payload, dict) and isinstance(payload.get("sources"), list) else 0,
        "errors": errors,
    }
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print("Sources checked: " + str(result["source_count"]))
        if errors:
            for error in errors:
                print("ERROR: " + error)
        else:
            print("PASS: source registry structure is valid")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
