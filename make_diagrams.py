"""Generate 3D and 2D diagrams from the sales CSV into diagrams/.

Usage: python3 python/make_diagrams.py data/sales_train.csv diagrams
Needs numpy and matplotlib.
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import Normalize  # noqa: E402
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401,E402

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def load_grid(path):
    """Mean OrderCount on a (weekday x week) grid, smoothed across weeks."""
    rows = np.genfromtxt(path, delimiter=",", names=True, dtype=None, encoding="utf-8")
    grid = np.full((7, 53), np.nan)
    acc = np.zeros((7, 53)); cnt = np.zeros((7, 53))
    for r in rows:
        d, w = int(r["DayOfWeek"]) - 1, int(r["Week"]) - 1
        if 0 <= d < 7 and 0 <= w < 53:
            acc[d, w] += r["OrderCount"]; cnt[d, w] += 1
    with np.errstate(invalid="ignore", divide="ignore"):
        grid = acc / cnt
    # fill gaps along weeks, then 3-week moving average
    for d in range(7):
        ok = ~np.isnan(grid[d])
        grid[d] = np.interp(np.arange(53), np.where(ok)[0], grid[d][ok])
    k = np.ones(3) / 3
    smooth = np.array([np.convolve(np.pad(g, 1, mode="edge"), k, mode="valid") for g in grid])
    return rows, smooth


def save(fig, out, name):
    path = os.path.join(out, name)
    fig.savefig(path, dpi=130, bbox_inches="tight")
    plt.close(fig)
    print("wrote", path)


def mesh_surface(grid, out):
    W, D = np.meshgrid(np.arange(53), np.arange(7))
    fig = plt.figure(figsize=(10, 7)); ax = fig.add_subplot(projection="3d")
    ax.plot_surface(W, D, grid, cmap="viridis", edgecolor="k", linewidth=0.15, alpha=0.95)
    ax.set(xlabel="Week", ylabel="Day", zlabel="Mean orders", title="3D mesh: mean orders by week and weekday")
    ax.set_yticks(range(7), DAYS); ax.view_init(elev=28, azim=-58)
    save(fig, out, "3d_mesh_surface.png")


def wireframe(grid, out):
    W, D = np.meshgrid(np.arange(53), np.arange(7))
    fig = plt.figure(figsize=(10, 7)); ax = fig.add_subplot(projection="3d")
    ax.plot_wireframe(W, D, grid, rstride=1, cstride=2, color="tab:blue", linewidth=0.7)
    ax.set(xlabel="Week", ylabel="Day", zlabel="Mean orders", title="3D wireframe: mean orders")
    ax.set_yticks(range(7), DAYS); ax.view_init(elev=24, azim=-62)
    save(fig, out, "3d_wireframe.png")


def wiring_graph(grid, out):
    """3D 'wiring' diagram: each weekday is a wire running through the year, height = mean orders."""
    fig = plt.figure(figsize=(11, 7)); ax = fig.add_subplot(projection="3d")
    cmap = plt.get_cmap("plasma")
    norm = Normalize(grid.min(), grid.max())
    for d in range(7):
        ax.plot(np.arange(53), np.full(53, d), grid[d], color=cmap(norm(grid[d].mean())), lw=2)
    for w in range(0, 53, 8):
        ax.plot(np.full(7, w), np.arange(7), grid[:, w], color="0.6", lw=0.6, alpha=0.7)
    ax.set(xlabel="Week", ylabel="Day", zlabel="Mean orders", title="3D wiring: one wire per weekday, cross-links per 8 weeks")
    ax.set_yticks(range(7), DAYS); ax.view_init(elev=22, azim=-66)
    save(fig, out, "3d_wiring.png")


def voxel_bars(grid, out):
    """3D voxel-style blocks for the 7 x 12 month-by-weekday grid."""
    rows_m = np.zeros((7, 12))
    rows, _ = load_grid(sys.argv[1])
    cnt = np.zeros((7, 12))
    for r in rows:
        d, m = int(r["DayOfWeek"]) - 1, int(r["Month"]) - 1
        if 0 <= d < 7 and 0 <= m < 12:
            rows_m[d, m] += r["OrderCount"]; cnt[d, m] += 1
    rows_m = rows_m / np.maximum(cnt, 1)
    fig = plt.figure(figsize=(10, 7)); ax = fig.add_subplot(projection="3d")
    xs, ys = np.meshgrid(np.arange(12), np.arange(7))
    ax.bar3d(xs.ravel(), ys.ravel(), np.zeros(xs.size), 0.8, 0.8, rows_m.ravel(),
             color=plt.cm.YlOrRd(rows_m.ravel() / rows_m.max()), shade=True)
    ax.set(xlabel="Month", ylabel="Day", zlabel="Mean orders", title="3D voxel blocks: mean orders by month and weekday")
    ax.set_xticks(range(12), ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]); ax.set_yticks(range(7), DAYS)
    ax.view_init(elev=30, azim=-50)
    save(fig, out, "3d_voxel_blocks.png")


def contour_3d(grid, out):
    W, D = np.meshgrid(np.arange(53), np.arange(7))
    fig = plt.figure(figsize=(10, 7)); ax = fig.add_subplot(projection="3d")
    ax.plot_surface(W, D, grid, cmap="coolwarm", alpha=0.6, linewidth=0)
    for z in np.linspace(grid.min(), grid.max(), 8):
        ax.contour(W, D, grid, levels=[z], zdir="z", offset=z, colors="k", linewidths=0.6)
    ax.set(xlabel="Week", ylabel="Day", zlabel="Mean orders", title="3D surface with level contours")
    ax.set_yticks(range(7), DAYS); ax.view_init(elev=32, azim=-60)
    save(fig, out, "3d_surface_contours.png")


def network(out):
    """Flowchart-style network graph of the iiko project (2D diagram, drawn with matplotlib)."""
    nodes = {"CSV": (0, 1), "Python": (1, 2), "C": (1, 1.3), "C++": (1, 0.6), "Bash": (1, 0),
             "JavaScript": (1, -0.6), "TypeScript": (2, -0.6), "Dashboard": (3, 0.6), "Notebook": (3, 1.5)}
    edges = [("CSV", "Python"), ("CSV", "C"), ("CSV", "C++"), ("CSV", "Bash"), ("CSV", "JavaScript"),
             ("JavaScript", "TypeScript"), ("Python", "Dashboard"), ("TypeScript", "Dashboard"), ("CSV", "Notebook")]
    fig, ax = plt.subplots(figsize=(10, 5))
    for a, b in edges:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="-|>", color="0.4", lw=1.2))
    for name, (x, y) in nodes.items():
        ax.scatter(x, y, s=900, color="tab:blue", zorder=3)
        ax.text(x, y, name, ha="center", va="center", color="white", fontsize=9, zorder=4)
    ax.set_title("Network diagram: data flow between the tools"); ax.axis("off")
    save(fig, out, "2d_network.png")


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    _, grid = load_grid(sys.argv[1])
    mesh_surface(grid, out)
    wireframe(grid, out)
    wiring_graph(grid, out)
    voxel_bars(grid, out)
    contour_3d(grid, out)
    network(out)


if __name__ == "__main__":
    main()
