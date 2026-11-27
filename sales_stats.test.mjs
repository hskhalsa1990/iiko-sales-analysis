// Tests for the compiled TypeScript module. Run after `npm run build:ts`.
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";
import { parseCsv, summarise, median } from "./dist/sales_stats.js";

const here = dirname(fileURLToPath(import.meta.url));
const sample = "Date,Month,DayOfWeek,OrderCount\n2017-01-01,1,1,100\n2017-01-02,1,1,200\n2017-02-05,2,7,0\n2017-02-06,2,7,300\n";

test("summary of a small sample", () => {
  const s = summarise(parseCsv(sample));
  assert.equal(s.days, 4);
  assert.equal(s.total_orders, 600);
  assert.equal(s.mean_per_day, 150);
  assert.equal(s.zero_order_days, 1);
  assert.equal(s.weekday_mean["Mon"], 150);
});

test("median handles odd and even counts", () => {
  assert.equal(median([3, 1, 2]), 2);
  assert.equal(median([4, 1, 2, 3]), 2.5);
});

test("real data file matches the Python reference", () => {
  const s = summarise(parseCsv(readFileSync(join(here, "sales_train.csv"), "utf-8")));
  assert.equal(s.days, 906);
  assert.equal(s.total_orders, 227328);
  assert.equal(s.zero_order_days, 3);
});
