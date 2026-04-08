# Data Quality Scorecard

Python project that profiles tabular source data, runs quality checks, and writes a compact scorecard for pipeline owners. It is designed to read like a practical data-engineering utility.

## What It Shows

- data validation and profiling
- quality scoring
- issue aggregation by severity
- clean JSON outputs for reporting

## Scripts

```bash
python -m unittest
python src/scorecard.py --input data/customers.csv --output out/scorecard.json
```
