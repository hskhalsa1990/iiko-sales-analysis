/** Shape of the summary, shared by the Node tool and the browser dashboard. */
export interface SalesSummary {
  days: number;
  total_orders: number;
  mean_per_day: number;
  median_per_day: number;
  zero_order_days: number;
  weekday_mean: Record<string, number>;
  month_mean: Record<string, number>;
}

export type CsvRow = Record<string, string>;
