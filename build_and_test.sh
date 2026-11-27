#!/usr/bin/env bash
# Build and check every tool in this project, then compare the outputs (run from the project folder).
set -euo pipefail
CSV=sales_train.csv
OUT=build
mkdir -p "$OUT"

echo "== Python"
python3 sales_stats.py "$CSV" stats.json > "$OUT/python.txt"
python3 sales_stats.py "$CSV" stats.js > /dev/null

echo "== C"
gcc -std=c99 -O2 -Wall -Wextra -o "$OUT/sales_c" sales_stats.c
"$OUT/sales_c" "$CSV" > "$OUT/c.txt"

echo "== C++"
g++ -std=c++17 -O2 -Wall -Wextra -o "$OUT/sales_cpp" sales_stats.cpp
"$OUT/sales_cpp" "$CSV" > "$OUT/cpp.txt"

echo "== Bash (awk)"
bash weekday_report.sh "$CSV" > "$OUT/bash.txt"

echo "== Rust (needs cargo)"
if command -v cargo >/dev/null; then cargo run --quiet --release -- "$CSV" > "$OUT/rust.txt"; else echo "skipped: cargo not found"; fi

echo "== Go (needs go)"
if command -v go >/dev/null; then go run . "$CSV" > "$OUT/go.txt"; else echo "skipped: go not found"; fi

echo "== Compare C, C++, Python"
diff "$OUT/c.txt" "$OUT/cpp.txt"
diff "$OUT/c.txt" "$OUT/python.txt"
echo "C, C++ and Python agree."
echo "== Compare weekday lines (Bash)"
diff <(grep weekday "$OUT/c.txt") <(grep weekday "$OUT/bash.txt") && echo "Bash weekday values agree."
echo "All checks done. Open index.html in a browser for the dashboard."
