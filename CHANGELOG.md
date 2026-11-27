# Changelog

## 0.3.0
- Added Python unit tests (`tests/`), run with `python3 -m unittest discover -s tests`.
- Added a GitHub Actions workflow (`.github/workflows/ci.yml`) that runs the Python tests, the C and C++ build with cross-check, and compiles and runs the Rust and Go programs. This is how Rust and Go are verified, since they could not be compiled in the build environment.
- Fixed a warning in the tests.

## 0.2.0
- C, C++, Bash, Rust and Go versions of the weekday summary.
- Bootstrap 5 dashboard with 56 charts.
- `build_and_test.sh` cross-checks the outputs.

## 0.1.0
- Python reference script and notebook.

## 0.4.0
- JavaScript (Node) summary: `js/sales_stats.js`, with tests in `js/test/` (Node test runner).
- TypeScript: typed summary in `ts/src/sales_stats.ts` (compiled to `ts/dist/`), shared types in `ts/src/types.ts`, tests in `ts/test/`.
- Browser dashboard logic now written in TypeScript (`ts/src/dashboard.ts`), compiled to `web/js/dashboard.js`. The old plain-JS browser file was removed.
- `package.json` scripts: `build:ts`, `build:dashboard`, `test:js`, `test:ts`, `test`.
- Build notes: run `npm install` first. It installs TypeScript and `@types/node`.

## 0.5.0
- `python/make_diagrams.py`: 3D mesh, wireframe, wiring, voxel blocks and contour surfaces, plus a 2D network diagram (in `diagrams/`).
- `diagrams/code_structure.md`: Mermaid class and flow diagrams for every language.
- Smoke test for the diagram script (`tests/test_diagrams.py`).

## 0.6.0
- Flattened: all files are in one folder, with no subfolders.
- Removed the GitHub Actions workflow (`.github/workflows/`), because GitHub requires that folder. It can be added back in a `.github` folder if you want CI.
- Paths, imports and configs updated for the flat layout. All Python, JavaScript, TypeScript and build checks pass after the change.
- The dashboard now links to `fig_NN.png` and `style.css` in the same folder.
