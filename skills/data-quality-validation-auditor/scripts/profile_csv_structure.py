#!/usr/bin/env python3
"""Stream a CSV and report structural/missing-cell counts without printing values."""
import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path


def profile(path, encoding="utf-8-sig", delimiter=",", null_tokens=None):
    if len(delimiter) != 1:
        raise ValueError("delimiter must be exactly one character")
    nulls = {""} | {value.strip().casefold() for value in (null_tokens or [])}
    try:
        with path.open("r", encoding=encoding, newline="") as stream:
            reader = csv.reader(stream, delimiter=delimiter, strict=True)
            try:
                header = next(reader)
            except StopIteration:
                raise ValueError("CSV is empty and has no header") from None
            rows = 0
            widths = Counter()
            blank_counts = [0] * len(header)
            present_counts = [0] * len(header)
            for row in reader:
                rows += 1
                widths[len(row)] += 1
                for index, value in enumerate(row[:len(header)]):
                    present_counts[index] += 1
                    if value.strip().casefold() in nulls:
                        blank_counts[index] += 1
    except (OSError, UnicodeError, csv.Error) as exc:
        raise ValueError(f"cannot read CSV safely: {exc}") from None

    header_counts = Counter(header)
    columns = []
    for index, name in enumerate(header):
        present = present_counts[index]
        columns.append({
            "index": index,
            "header": name,
            "present_cells": present,
            "blank_cells": blank_counts[index],
            "blank_rate_among_present": blank_counts[index] / present if present else None,
            "missing_positions_from_short_rows": rows - present,
        })
    return {
        "file_name": path.name,
        "rows": rows,
        "columns": len(header),
        "header": header,
        "blank_header_count": sum(not name.strip() for name in header),
        "duplicate_headers": sorted(name for name, count in header_counts.items() if count > 1),
        "rows_with_wrong_width": sum(count for width, count in widths.items() if width != len(header)),
        "short_rows": sum(count for width, count in widths.items() if width < len(header)),
        "long_rows": sum(count for width, count in widths.items() if width > len(header)),
        "columns_profile": columns,
        "null_tokens_treated_as_blank": sorted(nulls),
        "scope": "structural CSV profile only; no semantic, referential, lineage or inference validation",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--encoding", default="utf-8-sig", help="Input text encoding (default: utf-8-sig)")
    parser.add_argument("--delimiter", default=",", help="One-character delimiter (default: comma)")
    parser.add_argument("--null-token", action="append", default=[], help="Additional known blank token; repeat as needed")
    args = parser.parse_args()
    try:
        report = profile(args.csv_file, args.encoding, args.delimiter, args.null_token)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
