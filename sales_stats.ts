// Summary statistics for the iiko daily sales CSV (TypeScript, Node.js).
// Build and run:  npm run build:ts && node ts/dist/sales_stats.js data/sales_train.csv
import { readFileSync } from "node:fs";
import type { CsvRow, SalesSummary } from "./types.js";

export const DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"] as const;
export const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"] as const;

export function parseCsv(text: string): CsvRow[] {
  const lines = text.split(/\r?\n/).filter((l) => l.trim() !== "");
  const header = lines[0].split(",");
  return lines.slice(1).map((line) => {
    const cells = line.split(",");
    const row: CsvRow = {};
    header.forEach((h, i) => { row[h] = cells[i] ?? ""; });
    return row;
  });
}

const mean = (xs: number[]): number => xs.reduce((a, b) => a + b, 0) / xs.length;

export function median(xs: number[]): number {
  const s = [...xs].sort((a, b) => a - b);
  const n = s.length;
  return n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2;
}

const round2 = (x: number): number => Math.round(x * 100) / 100;

export function summarise(rows: CsvRow[]): SalesSummary {
  const orders = rows.map((r) => Number(r.OrderCount));
  const byDay = new Map<number, number[]>();
  const byMonth = new Map<number, number[]>();
  for (const r of rows) {
    const o = Number(r.OrderCount);
    const d = Number(r.DayOfWeek), m = Number(r.Month);
    byDay.set(d, [...(byDay.get(d) ?? []), o]);
    byMonth.set(m, [...(byMonth.get(m) ?? []), o]);
  }
  const weekday_mean: Record<string, number> = {};
  [...byDay.keys()].sort((a, b) => a - b).forEach((d) => {
    if (d >= 1 && d <= 7) weekday_mean[DAYS[d - 1]] = round2(mean(byDay.get(d)!));
  });
  const month_mean: Record<string, number> = {};
  [...byMonth.keys()].sort((a, b) => a - b).forEach((m) => {
    if (m >= 1 && m <= 12) month_mean[MONTHS[m - 1]] = round2(mean(byMonth.get(m)!));
  });
  return {
    days: rows.length,
    total_orders: orders.reduce((a, b) => a + b, 0),
    mean_per_day: round2(mean(orders)),
    median_per_day: median(orders),
    zero_order_days: orders.filter((o) => o === 0).length,
    weekday_mean,
    month_mean,
  };
}

function main(): void {
  const path = process.argv[2];
  if (!path) {
    console.error("usage: node ts/dist/sales_stats.js data.csv");
    process.exit(1);
  }
  const s = summarise(parseCsv(readFileSync(path, "utf-8")));
  console.log(`days=${s.days} total_orders=${s.total_orders} mean_per_day=${s.mean_per_day.toFixed(2)} ` +
    `median=${s.median_per_day.toFixed(1)} zero_days=${s.zero_order_days}`);
  for (const [d, v] of Object.entries(s.weekday_mean)) console.log(`weekday ${d}: ${v.toFixed(2)}`);
}

// Run only when executed directly, not when imported by the tests.
if (process.argv[1] && process.argv[1].endsWith("sales_stats.js")) main();
