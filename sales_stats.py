"""Summary statistics for the iiko daily sales CSV (standard library only).

Usage: python python/sales_stats.py data/sales_train.csv [stats.json]
"""
import csv
import json
import statistics
import sys
from collections import defaultdict

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def summarise(rows):
    orders = [int(r["OrderCount"]) for r in rows]
    by_day = defaultdict(list)
    by_month = defaultdict(list)
    for r in rows:
        by_day[int(r["DayOfWeek"])].append(int(r["OrderCount"]))
        by_month[int(r["Month"])].append(int(r["OrderCount"]))
    return {
        "days": len(rows),
        "total_orders": sum(orders),
        "mean_per_day": round(statistics.fmean(orders), 2),
        "median_per_day": statistics.median(orders),
        "zero_order_days": sum(1 for o in orders if o == 0),
        "weekday_mean": {DAYS[d - 1]: round(statistics.fmean(v), 2) for d, v in sorted(by_day.items())},
        "month_mean": {MONTHS[m - 1]: round(statistics.fmean(v), 2) for m, v in sorted(by_month.items())},
    }


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    stats = summarise(load(sys.argv[1]))
    print(f"days={stats['days']} total_orders={stats['total_orders']} mean_per_day={stats["mean_per_day"]:.2f} "
          f"median={stats["median_per_day"]:.1f} zero_days={stats['zero_order_days']}")
    for name, v in stats["weekday_mean"].items():
        print(f"weekday {name}: {v:.2f}")
    if len(sys.argv) > 2:
        out = sys.argv[2]
        with open(out, "w", encoding="utf-8") as f:
            if out.endswith(".js"):   # for the web page, which cannot fetch files opened from disk
                f.write("window.SALES_STATS = " + json.dumps(stats, indent=2, ensure_ascii=False) + ";\n")
            else:
                json.dump(stats, f, indent=2, ensure_ascii=False)
        print(f"wrote {out}", file=sys.stderr)


if __name__ == "__main__":
    main()
