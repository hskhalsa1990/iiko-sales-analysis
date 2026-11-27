// Browser dashboard logic, typed. Compiled to web/js/dashboard.js.
// Reads window.SALES_STATS, written by python/sales_stats.py into web/stats.js.
import type { SalesSummary } from "./types.js";

declare global {
  interface Window { SALES_STATS?: SalesSummary; }
}

function renderKpis(s: SalesSummary): void {
  const kpis: [string, string][] = [
    ["Days in data", s.days.toLocaleString()],
    ["Total orders", s.total_orders.toLocaleString()],
    ["Mean orders per day", s.mean_per_day.toFixed(2)],
    ["Median orders per day", s.median_per_day.toFixed(0)],
    ["Zero-order days", String(s.zero_order_days)],
  ];
  const host = document.getElementById("kpis");
  if (!host) return;
  host.innerHTML = kpis.map(([k, v]) =>
    `<div class="col-6 col-md-4 col-lg"><div class="card kpi h-100 shadow-sm p-3">` +
    `<div class="small text-secondary">${k}</div><div class="value">${v}</div></div></div>`).join("");
}

function renderWeekdays(s: SalesSummary): void {
  const entries = Object.entries(s.weekday_mean);
  const max = Math.max(...entries.map(([, v]) => v));
  const bars = document.getElementById("bars");
  const rows = document.getElementById("wd-rows");
  if (bars) {
    bars.innerHTML = entries.map(([d, v]) =>
      `<div class="bar-wrap"><div class="bar" style="height:${((v / max) * 100).toFixed(1)}%">` +
      `<span>${v.toFixed(0)}</span></div><div class="label">${d}</div></div>`).join("");
  }
  if (rows) {
    rows.innerHTML = entries.map(([d, v]) =>
      `<tr><td>${d}</td><td class="text-end">${v.toFixed(2)}</td></tr>`).join("");
  }
}

function start(): void {
  const s = window.SALES_STATS;
  const main = document.querySelector("main");
  if (!s) {
    main?.insertAdjacentHTML("afterbegin", '<div class="alert alert-warning">stats.js not found.</div>');
    return;
  }
  renderKpis(s);
  renderWeekdays(s);
}

document.addEventListener("DOMContentLoaded", start);
