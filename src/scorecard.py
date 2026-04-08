from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from datetime import date
from pathlib import Path


REQUIRED_FIELDS = {"customer_id", "email", "country", "signup_date", "lifetime_value"}


def load_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def build_scorecard(rows: list[dict[str, str]]) -> dict[str, object]:
    missing_fields = [sorted(REQUIRED_FIELDS.difference(row)) for row in rows if REQUIRED_FIELDS.difference(row)]
    duplicates = 0
    invalid_emails = 0
    missing_country = 0
    invalid_signup_date = 0
    zero_value_rows = 0
    seen_ids = set()

    for row in rows:
      customer_id = row["customer_id"].strip()
      if customer_id in seen_ids:
          duplicates += 1
      seen_ids.add(customer_id)
      if "@" not in row["email"]:
          invalid_emails += 1
      if not row["country"].strip():
          missing_country += 1
      try:
          date.fromisoformat(row["signup_date"])
      except ValueError:
          invalid_signup_date += 1
      if float(row["lifetime_value"]) <= 0:
          zero_value_rows += 1

    issue_counts = Counter(
        {
            "missing_required_fields": len(missing_fields),
            "duplicate_customer_id": duplicates,
            "invalid_email": invalid_emails,
            "missing_country": missing_country,
            "invalid_signup_date": invalid_signup_date,
            "non_positive_lifetime_value": zero_value_rows,
        }
    )
    total_issues = sum(issue_counts.values())
    score = max(0, 100 - total_issues * 12)
    return {
        "row_count": len(rows),
        "score": score,
        "issue_counts": dict(issue_counts),
        "severity": "healthy" if score >= 85 else "warning" if score >= 60 else "critical",
    }


def run(input_path: Path, output_path: Path) -> dict[str, object]:
    scorecard = build_scorecard(load_rows(input_path))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(scorecard, indent=2), encoding="utf-8")
    return scorecard


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a data quality scorecard")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(run(args.input, args.output), indent=2))


if __name__ == "__main__":
    main()
