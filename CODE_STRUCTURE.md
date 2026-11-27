# Code structure per language

## Python (`python/`)
```mermaid
classDiagram
    class sales_stats {
        +load(path) list
        +summarise(rows) dict
        +main()
    }
    class make_diagrams {
        +load_grid(path)
        +mesh_surface(grid, out)
        +wireframe(grid, out)
        +wiring_graph(grid, out)
        +voxel_bars(grid, out)
        +contour_3d(grid, out)
        +network(out)
    }
    make_diagrams ..> sales_stats : shares CSV format
```

## C (`c/sales_stats.c`)
```mermaid
flowchart TD
    A[main] --> B[find_column x3]
    A --> C[read rows into array]
    C --> D[sum, zeros, weekday sums]
    C --> E[qsort for median]
    D --> F[printf summary]
    E --> F
```

## C++ (`cpp/sales_stats.cpp`)
```mermaid
classDiagram
    class Row {
        +int orders
        +int day_of_week
        +int month
    }
    class Summary {
        +split(line) vector
        +column_index(header, name) int
        +main() int
    }
    Summary --> Row : builds
```

## Bash (`bash/weekday_report.sh`)
```mermaid
sequenceDiagram
    participant U as User
    participant S as weekday_report.sh
    participant A as awk
    U->>S: bash weekday_report.sh data.csv
    S->>A: pass CSV
    A-->>S: header map, then per-weekday sums
    S-->>U: summary and weekday means
```

## Rust (`rust/src/main.rs`)
```mermaid
flowchart LR
    A[env::args] --> B[fs::read_to_string]
    B --> C[column positions]
    C --> D[iterate rows]
    D --> E[BTreeMap weekday -> sum, count]
    E --> F[println summary]
```

## Go (`go/main.go`)
```mermaid
flowchart LR
    A[os.Args] --> B[csv.NewReader ReadAll]
    B --> C[index columns]
    C --> D[loop records]
    D --> E["arrays sum/cnt [8]"]
    E --> F[fmt.Printf]
```

## JavaScript (`js/sales_stats.js`)
```mermaid
flowchart TD
    A[parseCsv] --> B[summarise]
    B --> C[mean, median]
    B --> D[weekdayMean, monthMean]
    D --> E[console.log]
```

## TypeScript (`ts/src/`)
```mermaid
classDiagram
    class SalesSummary {
        <<interface>>
        +days: number
        +total_orders: number
        +weekday_mean: Record
    }
    class CsvRow {
        <<type>>
    }
    class sales_stats_ts {
        +parseCsv(text) CsvRow[]
        +summarise(rows) SalesSummary
        +median(xs) number
    }
    class dashboard_ts {
        +renderKpis(s)
        +renderWeekdays(s)
        +start()
    }
    sales_stats_ts ..> SalesSummary
    dashboard_ts ..> SalesSummary
    sales_stats_ts ..> CsvRow
```

## HTML, CSS and Bootstrap 5 (`web/`)
```mermaid
flowchart TB
    H[index.html] --> B[Bootstrap 5 CSS, CDN]
    H --> S[css/style.css]
    H --> ST[stats.js]
    H --> D[js/dashboard.js]
    D -->|reads| ST
    H --> G[figures/ 56 PNG]
```
