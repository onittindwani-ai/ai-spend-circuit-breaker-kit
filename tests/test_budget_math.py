from __future__ import annotations

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import budget_math as bm  # noqa: E402


class ParseAppsTests(unittest.TestCase):
    def test_weights(self):
        self.assertEqual(bm.parse_apps("a:50,b:30"), [("a", 50.0), ("b", 30.0)])

    def test_default_weight_and_single_default_app(self):
        self.assertEqual(bm.parse_apps("a,b"), [("a", 1.0), ("b", 1.0)])
        self.assertEqual(bm.parse_apps(None), [("all-apps", 1.0)])

    def test_errors(self):
        for bad in ("a:0", "a:-1", "a:x", "a:1,a:2", ":5"):
            with self.assertRaises(bm.BudgetError, msg=bad):
                bm.parse_apps(bad)


class ComputeTests(unittest.TestCase):
    def test_example_from_the_readme(self):
        result = bm.compute(200, bm.parse_apps("chatbot:50,summaries:30,internal:20"), reserve_pct=10)
        self.assertEqual(result["organization_hard_limit"], 180.0)
        limits = {r["app"]: r["hard_limit_monthly"] for r in result["apps"]}
        self.assertEqual(limits, {"chatbot": 90.0, "summaries": 54.0, "internal": 36.0})
        self.assertEqual(result["sum_of_app_limits"], 180.0)

    def test_app_limits_never_exceed_the_organization_limit(self):
        for monthly in (7, 33.33, 100, 1234.56):
            for reserve in (0, 5, 10, 33.3):
                result = bm.compute(monthly, bm.parse_apps("a:1,b:1,c:1"), reserve_pct=reserve)
                self.assertLessEqual(result["sum_of_app_limits"], result["organization_hard_limit"] + 1e-9)
                self.assertLessEqual(result["organization_hard_limit"], monthly)

    def test_watch_figures(self):
        result = bm.compute(300, [("x", 1.0)], reserve_pct=0, days=30, alert_pct=70)
        row = result["apps"][0]
        self.assertEqual(row["hard_limit_monthly"], 300.0)
        self.assertEqual(row["watch_daily"], 10.0)
        self.assertEqual(row["alert_at"], 210.0)

    def test_validation(self):
        with self.assertRaises(bm.BudgetError):
            bm.compute(0, [("a", 1)])
        with self.assertRaises(bm.BudgetError):
            bm.compute(100, [("a", 1)], reserve_pct=100)
        with self.assertRaises(bm.BudgetError):
            bm.compute(100, [("a", 1)], days=10)
        with self.assertRaises(bm.BudgetError):
            bm.compute(100, [("a", 1)], alert_pct=0)


class CommandLineTests(unittest.TestCase):
    def test_text_and_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = bm.main(["--monthly", "200", "--apps", "a:1,b:1"])
        self.assertEqual(code, 0)
        self.assertIn("Organization hard limit", buf.getvalue())
        buf = io.StringIO()
        with redirect_stdout(buf):
            bm.main(["--monthly", "200", "--json"])
        self.assertEqual(json.loads(buf.getvalue())["organization_hard_limit"], 180.0)

    def test_bad_input_returns_2(self):
        err = io.StringIO()
        old = sys.stderr
        sys.stderr = err
        try:
            code = bm.main(["--monthly", "-5"])
        finally:
            sys.stderr = old
        self.assertEqual(code, 2)
        self.assertIn("above zero", err.getvalue())


if __name__ == "__main__":
    unittest.main()
