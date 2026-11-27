# iiko Sales Analysis: multi-language project

Restaurant sales analysis (daily orders, 2017 to 2019), written in Python, C, C++, Bash, Rust, Go, JavaScript and TypeScript, with a Bootstrap 5 dashboard, 3D diagrams and a Jupyter notebook. Based on the `RF_Sales_Analysis` example from [iiko-api](https://github.com/fisher85/iiko-api) (author Semyon Fudov, MIT).

## Generated diagrams

These six diagrams are produced by `make_diagrams.py` from `sales_train.csv`.

### 3D mesh surface
![3D mesh surface](3d_mesh_surface.png)

### 3D wireframe
![3D wireframe](3d_wireframe.png)

### 3D wiring
![3D wiring](3d_wiring.png)

### 3D voxel blocks
![3D voxel blocks](3d_voxel_blocks.png)

### 3D surface with contours
![3D surface with contours](3d_surface_contours.png)

### 2D network diagram
![2D network diagram](2d_network.png)

### Data flow between the tools
```mermaid
flowchart LR
    CSV[(sales_train.csv)] --> PY[Python<br/>sales_stats.py]
    CSV --> C[C<br/>sales_stats.c]
    CSV --> CPP[C++<br/>sales_stats.cpp]
    CSV --> SH[Bash + awk<br/>weekday_report.sh]
    CSV --> RS[Rust<br/>main.rs]
    CSV --> GO[Go<br/>main.go]
    CSV --> JS[JavaScript<br/>sales_stats.js]
    CSV --> TS[TypeScript<br/>sales_stats.ts]
    PY -->|stats.js| WEB[Dashboard<br/>index.html]
    TS -->|dashboard.js| WEB
```

Structure diagrams for each language (Mermaid class and flow diagrams) are in `CODE_STRUCTURE.md`.

## Files (all in one folder)

| File | What it is |
| :-- | :-- |
| `sales_stats.py` | Python summary (reference). Writes `stats.json` or `stats.js`. |
| `make_diagrams.py` | Generates the six diagrams above. |
| `sales_stats.c` | C summary (C99). |
| `sales_stats.cpp` | C++ summary (C++17). |
| `weekday_report.sh` | Bash + awk weekday report. |
| `main.rs`, `Cargo.toml` | Rust summary (Cargo). |
| `main.go`, `go.mod` | Go summary. |
| `sales_stats.js` | JavaScript (Node) summary. |
| `sales_stats.ts`, `types.ts` | TypeScript (Node) summary and shared types. |
| `dashboard.ts`, `dashboard.js` | Dashboard logic in TypeScript, and the compiled browser file. |
| `index.html`, `style.css` | Bootstrap 5 dashboard page and styles. |
| `stats.js`, `stats.json` | Summary output used by the dashboard. |
| `fig_01.png` to `fig_56.png` | Charts from the notebook, shown in the dashboard gallery. |
| `3d_*.png`, `2d_network.png` | The six generated diagrams. |
| `sales_train.csv`, `sales_test.csv` | Daily sales data. |
| `iiko_sales_analysis.ipynb` | Jupyter notebook (see the notebook section below). |
| `test_sales_stats.py`, `test_diagrams.py` | Python tests. |
| `sales_stats.test.js`, `sales_stats.test.mjs` | JavaScript and TypeScript tests. |
| `build_and_test.sh` | Builds and cross-checks all tools. |
| `package.json`, `tsconfig.json`, `tsconfig.browser.json` | Node and TypeScript setup. |
| `CODE_STRUCTURE.md` | Mermaid diagrams for each language. |
| `CHANGELOG.md` | Version history. |

## Running it

```
python3 -m unittest test_sales_stats test_diagrams   # Python tests
bash build_and_test.sh                              # build and compare C, C++, Python, Bash
npm install && npm test                             # JavaScript and TypeScript (needs Node.js)
npx tsc -p tsconfig.browser.json                    # rebuild dashboard.js after editing dashboard.ts
python3 make_diagrams.py sales_train.csv .          # regenerate the six diagrams
```

Open `index.html` in a browser for the dashboard. It loads Bootstrap 5 from a CDN, so it needs internet the first time.

## Notes on what was tested
- **Tested and matching:** Python, C, C++, JavaScript and TypeScript give the same summary. The Bash weekday values match them. All Python, JavaScript and TypeScript tests pass, and the diagram generator runs.
- **Not compiled here:** Rust and Go. No toolchain was available in the build environment. Run `cargo run --release -- sales_train.csv` and `go run . sales_train.csv` to check them.
- **Not viewed here:** the dashboard in a browser. Its JavaScript and HTML structure were checked.
- **Notebook:** run with Python, not Jupyter. Open it in Jupyter or VS Code once to confirm.

## Key numbers (training data)
- Days: 906. Total orders: 227,328. Mean per day: 250.91. Median: 222. Zero-order days: 3 (all on 1 January).
- Busiest weekday on average: Saturday (348.02). Quietest: Tuesday (180.06).

## Limits
- Two years of daily data is short for yearly patterns.
- The statistics are descriptive. The notebook has the forecast and simulation.
- `OrderSum` has implausible values; check its units before any revenue analysis.
- The PHP scripts and Telegram bot from iiko-api need the live iiko API, so they are not included.

MIT licence. Original examples by Semyon Fudov (https://fudov.ru).
