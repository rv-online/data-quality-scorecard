# Data Quality Scorecard

Python project that profiles source records, runs quality checks, and emits a scorecard for pipeline owners.

## Why This Exists

Intended to resemble the sort of operational data-quality utility analytics and platform teams maintain around critical tables.

## What This Demonstrates

- duplicate, missing-field, and invalid-date detection
- compact scoring model with issue aggregation by type
- JSON output suitable for reporting or alerting workflows

## Architecture

1. CSV inputs are loaded into a validation pass
1. rule checks count defect classes and compute a quality score
1. results are serialized into a concise operational scorecard

## Run It

```bash
python -m unittest
python src/scorecard.py --input data/customers.csv --output out/scorecard.json
```

## Verification

Use `python -m unittest` and inspect the generated scorecard JSON for review-ready output.
