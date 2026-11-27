// Summary statistics for the iiko daily sales CSV (Node.js, no dependencies).
// Usage: node js/sales_stats.js data/sales_train.csv
'use strict';
const fs = require('fs');

const DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

function parseCsv(text) {
  const lines = text.split(/\r?\n/).filter((l) => l.trim() !== '');
  const header = lines[0].split(',');
  return lines.slice(1).map((line) => {
    const cells = line.split(',');
    const row = {};
    header.forEach((h, i) => { row[h] = cells[i]; });
    return row;
  });
}

function mean(xs) {
  return xs.reduce((a, b) => a + b, 0) / xs.length;
}

function median(xs) {
  const s = [...xs].sort((a, b) => a - b);
  const n = s.length;
  return n % 2 ? s[(n - 1) / 2] : (s[n / 2 - 1] + s[n / 2]) / 2;
}

function summarise(rows) {
  const orders = rows.map((r) => Number(r.OrderCount));
  const byDay = {};
  const byMonth = {};
  rows.forEach((r) => {
    const o = Number(r.OrderCount);
    (byDay[Number(r.DayOfWeek)] ||= []).push(o);
    (byMonth[Number(r.Month)] ||= []).push(o);
  });
  const weekdayMean = {};
  Object.keys(byDay).map(Number).sort((a, b) => a - b)
    .forEach((d) => { weekdayMean[DAYS[d - 1]] = round2(mean(byDay[d])); });
  const monthMean = {};
  Object.keys(byMonth).map(Number).sort((a, b) => a - b)
    .forEach((m) => { monthMean[MONTHS[m - 1]] = round2(mean(byMonth[m])); });
  return {
    days: rows.length,
    total_orders: orders.reduce((a, b) => a + b, 0),
    mean_per_day: round2(mean(orders)),
    median_per_day: median(orders),
    zero_order_days: orders.filter((o) => o === 0).length,
    weekday_mean: weekdayMean,
    month_mean: monthMean,
  };
}

function round2(x) { return Math.round(x * 100) / 100; }

function main() {
  const path = process.argv[2];
  if (!path) {
    console.error('usage: node js/sales_stats.js data.csv');
    process.exit(1);
  }
  const s = summarise(parseCsv(fs.readFileSync(path, 'utf-8')));
  console.log(`days=${s.days} total_orders=${s.total_orders} mean_per_day=${s.mean_per_day.toFixed(2)} ` +
    `median=${s.median_per_day.toFixed(1)} zero_days=${s.zero_order_days}`);
  Object.entries(s.weekday_mean).forEach(([d, v]) => console.log(`weekday ${d}: ${v.toFixed(2)}`));
}

if (require.main === module) main();
module.exports = { parseCsv, summarise, DAYS, MONTHS };
