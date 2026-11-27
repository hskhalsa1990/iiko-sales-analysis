"""Unit tests for python/sales_stats.py. Run: python3 -m unittest discover -s tests"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sales_stats  # noqa: E402

SAMPLE = [
    {"OrderCount": "100", "DayOfWeek": "1", "Month": "1"},
    {"OrderCount": "200", "DayOfWeek": "1", "Month": "1"},
    {"OrderCount": "0", "DayOfWeek": "7", "Month": "2"},
    {"OrderCount": "300", "DayOfWeek": "7", "Month": "2"},
]


class SummariseTests(unittest.TestCase):
    def test_totals_and_counts(self):
        s = sales_stats.summarise(SAMPLE)
        self.assertEqual(s["days"], 4)
        self.assertEqual(s["total_orders"], 600)
        self.assertEqual(s["zero_order_days"], 1)

    def test_mean_and_median(self):
        s = sales_stats.summarise(SAMPLE)
        self.assertAlmostEqual(s["mean_per_day"], 150.0)
        self.assertEqual(s["median_per_day"], 150.0)

    def test_weekday_means(self):
        s = sales_stats.summarise(SAMPLE)
        self.assertEqual(s["weekday_mean"]["Mon"], 150.0)
        self.assertEqual(s["weekday_mean"]["Sun"], 150.0)

    def test_month_means(self):
        s = sales_stats.summarise(SAMPLE)
        self.assertEqual(s["month_mean"]["Jan"], 150.0)
        self.assertEqual(s["month_mean"]["Feb"], 150.0)


class FileTests(unittest.TestCase):
    def test_real_data_file_loads(self):
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sales_train.csv")
        s = sales_stats.summarise(sales_stats.load(path))
        self.assertEqual(s["days"], 906)
        self.assertEqual(s["total_orders"], 227328)
        self.assertEqual(s["zero_order_days"], 3)

    def test_js_output_is_written(self):
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "stats.js")
            csv_path = os.path.join(d, "t.csv")
            with open(csv_path, "w") as f:
                f.write("Date,Month,DayOfWeek,OrderCount\n2017-01-01,1,1,5\n2017-01-02,1,2,7\n")
            old = sys.argv
            sys.argv = ["x", csv_path, out]
            try:
                sales_stats.main()
            finally:
                sys.argv = old
            with open(out, encoding="utf-8") as fh:
                text = fh.read()
            self.assertTrue(text.startswith("window.SALES_STATS = "))


if __name__ == "__main__":
    unittest.main()
