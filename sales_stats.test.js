'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { parseCsv, summarise } = require('./sales_stats.js');

const sample = 'Date,Month,DayOfWeek,OrderCount\n2017-01-01,1,1,100\n2017-01-02,1,1,200\n2017-02-05,2,7,0\n2017-02-06,2,7,300\n';

test('totals, mean and zero days', () => {
  const s = summarise(parseCsv(sample));
  assert.equal(s.days, 4);
  assert.equal(s.total_orders, 600);
  assert.equal(s.mean_per_day, 150);
  assert.equal(s.zero_order_days, 1);
});

test('median of an even count averages the middle pair', () => {
  assert.equal(summarise(parseCsv(sample)).median_per_day, 150);
});

test('weekday and month means', () => {
  const s = summarise(parseCsv(sample));
  assert.equal(s.weekday_mean.Mon, 150);
  assert.equal(s.weekday_mean.Sun, 150);
  assert.equal(s.month_mean.Jan, 150);
});

test('real data file matches the Python reference', () => {
  const file = path.join(__dirname, 'sales_train.csv');
  const s = summarise(parseCsv(fs.readFileSync(file, 'utf-8')));
  assert.equal(s.days, 906);
  assert.equal(s.total_orders, 227328);
  assert.equal(s.zero_order_days, 3);
});
