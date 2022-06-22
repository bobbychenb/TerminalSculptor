import unittest

from src import cli
from scripts import idea_report


class CliHelperTests(unittest.TestCase):
    def test_make_uuid_length(self):
        uid = cli.make_uuid()
        self.assertEqual(8, len(uid))


class ReportHelperTests(unittest.TestCase):
    def test_strength_counter(self):
        data = [{"strength": "low"}, {"strength": "high"}, {"strength": "low"}]
        summary = idea_report.summarize_by_strength(data)
        self.assertEqual(2, summary["low"])
        self.assertEqual(1, summary["high"])

    def test_market_ranking(self):
        data = [
            {"market": "retail"},
            {"market": "finance"},
            {"market": "retail"},
        ]
        ranking = idea_report.summarize_markets(data)
        self.assertEqual(2, ranking["retail"])
        self.assertEqual(1, ranking["finance"])


if __name__ == "__main__":
    unittest.main()
