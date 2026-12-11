#!/usr/bin/env python3
"""Plot the saved Hitchin-base coordinates; requires NumPy and Matplotlib."""

import csv
import json
import os
from pathlib import Path
import tempfile

os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "esbt-hitchin-matplotlib"))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np


ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
BLUE, ORANGE, GREEN = "#2874A6", "#D16A2B", "#26856B"
GRAY = "#64717C"


def load_points():
    points = {}
    with (RESULTS / "image_points.csv").open(newline="") as stream:
        for row in csv.DictReader(stream):
            depths = tuple(int(row[k]) for k in ("d0", "d1", "d2"))
            points[depths] = [float(row[k]) for k in ("a", "b", "c")]
    examples = json.loads((RESULTS / "representative_points.json").read_text())
    highlighted = [tuple(r["depths"]) for r in examples]
    for row in examples:
        points[tuple(row["depths"])] = [row["coefficients"][k] for k in ("a", "b", "c")]
    complex_point = json.loads((RESULTS / "complex_square.json").read_text())
    return points, highlighted, complex_point


def save(fig, stem):
    for extension in ("png", "pdf", "svg"):
        fig.savefig(RESULTS / f"{stem}.{extension}", dpi=190, facecolor="white")
    plt.close(fig)


def plot_real(points, highlighted):
    values = np.array(list(points.values()))
    chosen = np.array([points[d] for d in highlighted])
    ratios = values[:, 1:] / values[:, :1]
    chosen_ratios = chosen[:, 1:] / chosen[:, :1]
    unique_ratios = {tuple(np.round(r, 9)) for r in ratios}

    fig = plt.figure(figsize=(12.8, 6.6))
    fig.suptitle("Computed points in the genus-two Hitchin base", x=.075, ha="left", y=.975,
                 fontsize=19, fontweight="medium")
    fig.text(.075, .91, r"$X:\ y^2=z(z^2-3)(z^2-1/3),\qquad q=(az^2+bz+c)\,dz^2/y^2$", fontsize=15)

    ax = fig.add_subplot(121, projection="3d")
    ax.scatter(*values.T, s=32, color=BLUE, alpha=.8, depthshade=False)
    ax.scatter(*chosen.T, s=145, marker="*", color=ORANGE, depthshade=False, zorder=10)
    ax.set_title(f"{len(points)} real coefficient triples", pad=10, fontsize=15)
    for j, label in enumerate(("a", "b", "c")):
        getattr(ax, f"set_{'xyz'[j]}label")(f"${label}$", labelpad=8)
        lo, hi = min(values[:, j].min(), 0), max(values[:, j].max(), 0)
        padding = .08*(hi-lo)
        getattr(ax, f"set_{'xyz'[j]}lim")(lo-padding, hi+padding)
    ax.view_init(elev=24, azim=-131)
    ax.set_box_aspect((1, .9, 1))
    ax.tick_params(labelsize=11, pad=0)
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.pane.fill = False
        axis.pane.set_edgecolor("#D8DEE3")
        axis._axinfo["grid"].update({"color": "#DDE3E8", "linewidth": .6})
    for depths in ((1, 1, 1), (5, 4, 3)):
        a, b, c = points[depths]
        ax.text(a, b, c+1.8, str(depths).replace(" ", ""), fontsize=11, color=ORANGE)

    bx = fig.add_subplot(122)
    bx.scatter(*ratios.T, s=30, color=BLUE, alpha=.85)
    bx.scatter(*chosen_ratios.T, s=165, marker="*", color=ORANGE, zorder=3)
    bx.set_title(f"{len(unique_ratios)} directions after removing scale", pad=15, fontsize=15)
    bx.set_xlabel("$b/a$")
    bx.set_ylabel("$c/a$")
    bx.grid(color="#E1E6EA", linewidth=.65)
    bx.set_axisbelow(True)
    bx.spines[["top", "right"]].set_visible(False)
    bx.margins(x=.15, y=.12)
    offsets = {(1,1,1): (10,-18), (2,1,1): (10,-20), (1,2,1): (-58,-23),
               (1,1,2): (10,12), (5,4,3): (-64,13)}
    for depths, xy in zip(highlighted, chosen_ratios):
        bx.annotate(str(depths).replace(" ", ""), xy, xytext=offsets[depths],
                    textcoords="offset points", color=ORANGE, fontsize=11,
                    arrowprops={"arrowstyle": "-", "color": "#B7BDC3", "lw": .7})

    fig.legend(handles=[Line2D([], [], marker="o", linestyle="none", color=BLUE,
                               markersize=6, label="Computed real points"),
                        Line2D([], [], marker="*", linestyle="none", color=ORANGE,
                               markersize=12, label="Five tabulated examples (labels are tree depths)")],
               loc="lower center", bbox_to_anchor=(.51, .095), frameon=False, ncol=2, fontsize=12)
    fig.text(.075, .035, "The right panel identifies scalar multiples: q/a = (z² + (b/a)z + c/a) dz²/y².",
             color=GRAY, fontsize=12)
    fig.subplots_adjust(left=.065, right=.97, top=.79, bottom=.24, wspace=.26)
    save(fig, "hitchin_base_points")
    return len(unique_ratios)


def plot_complex(point):
    values = np.array([point["coefficients"][k] for k in ("a", "b", "c")])
    fig, ax = plt.subplots(figsize=(9.2, 4.2))
    x, width = np.arange(3), .31
    for j, (label, color) in enumerate((("Real part", BLUE), ("Imaginary part", GREEN))):
        bars = ax.bar(x+(j-.5)*width, values[:, j], width=width, color=color, label=label)
        ax.bar_label(bars, fmt="%.4f", padding=4, fontsize=12)
    ax.axhline(0, color="#A0AAB3", linewidth=.8)
    ax.set_xticks(x, ("$a$", "$b$", "$c$"))
    ax.set_ylabel("Coefficient value")
    lo, hi = values.min(), values.max()
    ax.set_ylim(lo-.18*(hi-lo), hi+.24*(hi-lo))
    ax.yaxis.grid(True, color="#E1E6EA", linewidth=.65)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "bottom"]].set_visible(False)
    ax.set_title("One complex image point: its six real coordinates", loc="left", fontsize=17, pad=20)
    ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(.37, 1.03), ncol=2, fontsize=12)
    fig.text(.11, .035, r"Diagonal character $(1,1,0,0)$; $q=\omega^2$ and $b^2=4ac$.", color=GRAY, fontsize=12)
    fig.subplots_adjust(left=.11, right=.98, top=.78, bottom=.18)
    save(fig, "hitchin_base_complex_point")


def main():
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13,
                         "axes.labelsize": 14, "axes.edgecolor": "#74818A",
                         "axes.labelcolor": "#26333D", "text.color": "#26333D",
                         "xtick.color": "#46545F", "ytick.color": "#46545F",
                         "svg.fonttype": "none", "pdf.fonttype": 42})
    points, highlighted, complex_point = load_points()
    projective_count = plot_real(points, highlighted)
    plot_complex(complex_point)
    summary = {"real_points": len(points), "projective_real_directions": projective_count,
               "complex_points": 1, "highlighted_depths": highlighted,
               "basis": "q=(a z^2+b z+c) dz^2/y^2", "projective_chart": "(b/a,c/a)"}
    (RESULTS / "hitchin_base_plot_summary.json").write_text(json.dumps(summary, indent=2)+"\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
