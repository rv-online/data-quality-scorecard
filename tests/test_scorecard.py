import json
import unittest
from pathlib import Path

from src.scorecard import build_scorecard, load_rows, run


class ScorecardTests(unittest.TestCase):
    def test_build_scorecard_counts_quality_issues(self) -> None:
        scorecard = build_scorecard(load_rows(Path("data/customers.csv")))
        self.assertEqual(scorecard["row_count"], 7)
        self.assertEqual(scorecard["issue_counts"]["duplicate_customer_id"], 1)
        self.assertEqual(scorecard["issue_counts"]["invalid_signup_date"], 1)
        self.assertEqual(scorecard["severity"], "critical")

    def test_run_writes_output(self) -> None:
        output_path = Path("out/test-scorecard.json")
        run(Path("data/customers.csv"), output_path)
        on_disk = json.loads(output_path.read_text(encoding="utf-8"))
        self.assertEqual(on_disk["issue_counts"]["missing_country"], 1)


if __name__ == "__main__":
    unittest.main()
