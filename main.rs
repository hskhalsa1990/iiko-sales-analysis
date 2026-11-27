// Summary statistics for the iiko daily sales CSV (standard library only).
// Run: cargo run --release -- ../data/sales_train.csv
use std::collections::BTreeMap;
use std::env;
use std::fs;
use std::process;

const DAYS: [&str; 7] = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];

fn column(header: &[&str], name: &str) -> Option<usize> {
    header.iter().position(|h| *h == name)
}

fn main() {
    let path = match env::args().nth(1) {
        Some(p) => p,
        None => {
            eprintln!("usage: sales_stats data.csv");
            process::exit(1);
        }
    };
    let text = fs::read_to_string(&path).unwrap_or_else(|e| {
        eprintln!("cannot read {path}: {e}");
        process::exit(1);
    });

    let mut lines = text.lines();
    let header: Vec<&str> = lines.next().unwrap_or("").split(',').collect();
    let (c_order, c_dow) = match (column(&header, "OrderCount"), column(&header, "DayOfWeek")) {
        (Some(a), Some(b)) => (a, b),
        _ => {
            eprintln!("missing columns");
            process::exit(1);
        }
    };

    let mut total: i64 = 0;
    let mut days: i64 = 0;
    let mut zeros = 0;
    let mut by_day: BTreeMap<usize, (f64, u32)> = BTreeMap::new();
    for line in lines {
        let f: Vec<&str> = line.split(',').collect();
        if f.len() <= c_order.max(c_dow) {
            continue;
        }
        let orders: i64 = f[c_order].trim().parse().unwrap_or(0);
        let dow: usize = f[c_dow].trim().parse().unwrap_or(0);
        total += orders;
        days += 1;
        if orders == 0 {
            zeros += 1;
        }
        if (1..=7).contains(&dow) {
            let e = by_day.entry(dow).or_insert((0.0, 0));
            e.0 += orders as f64;
            e.1 += 1;
        }
    }
    if days == 0 {
        eprintln!("no data rows");
        process::exit(1);
    }
    println!(
        "days={} total_orders={} mean_per_day={:.2} zero_days={}",
        days,
        total,
        total as f64 / days as f64,
        zeros
    );
    for (d, (sum, n)) in by_day {
        println!("weekday {}: {:.2}", DAYS[d - 1], sum / n as f64);
    }
}
