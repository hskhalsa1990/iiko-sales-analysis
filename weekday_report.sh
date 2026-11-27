#!/usr/bin/env bash
# Weekday averages from the iiko sales CSV, using awk only (no Python needed).
# Usage: bash bash/weekday_report.sh data/sales_train.csv
set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "usage: $0 data.csv" >&2
  exit 1
fi
csv="$1"

awk -F',' '
  NR == 1 {
    for (i = 1; i <= NF; i++) col[$i] = i
    if (!("OrderCount" in col) || !("DayOfWeek" in col)) { print "missing columns" > "/dev/stderr"; exit 1 }
    split("Mon Tue Wed Thu Fri Sat Sun", names, " ")
    next
  }
  {
    d = $col["DayOfWeek"] + 0; o = $col["OrderCount"] + 0
    if (d >= 1 && d <= 7) { sum[d] += o; cnt[d]++ }
    total += o; days++
  }
  END {
    printf "days=%d total_orders=%d mean_per_day=%.2f\n", days, total, total / days
    for (d = 1; d <= 7; d++)
      if (cnt[d] > 0) printf "weekday %s: %.2f\n", names[d], sum[d] / cnt[d]
  }
' "$csv"
