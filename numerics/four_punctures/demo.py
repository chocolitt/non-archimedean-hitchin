#!/usr/bin/env python3
"""Regenerate the example data, convergence CSV, and trajectory figure."""

from __future__ import annotations

import cmath
import csv
import html
import json
import math
from pathlib import Path

import hopf


ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"


def tangent(z, coefficient, previous):
    value = 1j * cmath.sqrt(z * (z - 1) * (z - 2) / coefficient)
    if abs(value) == 0:
        raise ArithmeticError("Trajectory reached a puncture.")
    value /= abs(value)
    if (value * previous.conjugate()).real < 0:
        value = -value
    return value


def trajectory(seed, coefficient, step=.004, max_steps=20000):
    """Euclidean arclength RK4 of q(z)(dz/ds)^2 negative real.

    The local square-root sign is continued from the preceding tangent.
    Adaptive steps approach simple poles; closure terminates a regular leaf.
    """
    z = complex(seed)
    previous = 1j
    points = [z]
    closed = False
    for index in range(max_steps):
        separation = min(abs(z - a) for a in (0, 1, 2))
        if separation < .00002 or abs(z) > 20:
            break
        dt = min(step, separation / 8)
        v1 = tangent(z, coefficient, previous)
        v2 = tangent(z + dt * v1 / 2, coefficient, v1)
        v3 = tangent(z + dt * v2 / 2, coefficient, v2)
        v4 = tangent(z + dt * v3, coefficient, v3)
        following = z + dt * (v1 + 2 * v2 + 2 * v3 + v4) / 6
        if index > 100 and abs(following - seed) < dt * .8:
            points.append(complex(seed))
            closed = True
            break
        z, previous = following, v4
        points.append(z)
    return points, closed


def draw_figure(curves, coefficient):
    width, height = 1240, 890
    scale = 177
    center = complex(.8, 0)

    def project(z):
        return (width / 2 + (z.real - center.real) * scale,
                height / 2 + 35 - z.imag * scale)

    lines = []
    labels = []

    def line(points, color, thickness):
        lines.append((points, color, thickness))

    def label(x, y, text, color="#334155", size=18):
        labels.append((x, y, text, color, size))

    for x in range(-2, 5):
        line([project(complex(x, -1.7)), project(complex(x, 1.7))], "#e2e8f0", 1)
        px, _ = project(complex(x, 0))
        label(px - 4, 771, str(x), "#64748b", 15)
    for y in (-1.5, -1, -.5, 0, .5, 1, 1.5):
        line([project(complex(-2, y)), project(complex(3.6, y))], "#e2e8f0", 1)
    colors = ["#2563eb", "#3076d2", "#348dbb", "#2a9e9b", "#189f78",
              "#668f43", "#98783c", "#b25748"]
    for (points, closed), color in zip(curves, colors):
        line([project(z) for z in points], color, 2)
    line([project(0), project(1)], "#e35742", 5)
    line([project(2), project(3.6)], "#e35742", 5)
    label(70, 48, "A nonabelian SL2(Q2) local system on the four-punctured sphere", size=25)
    label(70, 82, "Vertical trajectories of its harmonic-map quadratic differential", size=20)
    label(70, 116, f"q = {coefficient.real:.15f} dz^2 / [z(z-1)(z-2)]", size=21)
    label(70, 805, "Colored curves: closed regular leaves, integrated by RK4.", size=19)
    label(70, 836, "Red: critical arcs [0,1] and [2,infinity].  Transverse cylinder width = 1.", size=19)
    label(70, 867, "The puncture at infinity lies outside this affine chart.", "#64748b", 17)
    circles = []
    for point in (0, 1, 2):
        x, y = project(complex(point))
        circles.append((x, y))
        label(x - 4, y - 13, str(point), "#0f172a", 19)

    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
             f'viewBox="0 0 {width} {height}">',
             '<rect width="100%" height="100%" fill="#fafcff"/>',
             '<defs><clipPath id="plot"><rect x="124" y="180" width="992" '
             'height="566"/></clipPath></defs><g clip-path="url(#plot)">']
    for points, color, thickness in lines:
        coordinates = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
        parts.append(f'<polyline points="{coordinates}" fill="none" stroke="{color}" '
                     f'stroke-width="{thickness}" stroke-linejoin="round"/>')
    parts.append("</g>")
    for x, y in circles:
        parts.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#fafcff" '
                     'stroke="#0f172a" stroke-width="2"/>')
    for x, y, text, color, size in labels:
        parts.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                     f'font-family="Arial, sans-serif">{html.escape(text)}</text>')
    parts.append("</svg>")
    (RESULTS / "trajectories.svg").write_text("\n".join(parts))

    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        return
    image = Image.new("RGB", (width, height), "#fafcff")
    layer = Image.new("RGB", (width, height), "#fafcff")
    drawing = ImageDraw.Draw(layer)
    for points, color, thickness in lines:
        drawing.line(points, fill=color, width=thickness)
    image.paste(layer.crop((124, 180, 1116, 746)), (124, 180))
    drawing = ImageDraw.Draw(image)
    for x, y in circles:
        drawing.ellipse((x - 5, y - 5, x + 5, y + 5), fill="#fafcff", outline="#0f172a", width=2)
    for x, y, text, color, size in labels:
        candidates = ["/System/Library/Fonts/Supplemental/Arial.ttf",
                      "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
        for candidate in candidates:
            if Path(candidate).exists():
                font = ImageFont.truetype(candidate, size)
                break
        else:
            font = ImageFont.load_default(size=size)
        drawing.text((x, y), text, fill=color, font=font, anchor="ls")
    image.save(RESULTS / "trajectories.png")


def write_json(name, value):
    (RESULTS / name).write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")


def main():
    RESULTS.mkdir(exist_ok=True)
    matrices = hopf.nonabelian_example()
    output = hopf.finite_energy(matrices, 2, 2)
    output["input_matrices"] = [m.rows() for m in matrices]
    write_json("nonabelian.json", output)
    write_json("nonabelian_input.json", {"p": 2, "t": 2,
                                        "matrices": [m.rows() for m in matrices]})
    write_json("complex_cross_ratio.json", hopf.finite_energy(matrices, 2, 2 + .6j))
    diagonal = hopf.diagonal_example()
    write_json("diagonal_log.json", hopf.diagonal_logarithmic(diagonal, 2, 2))
    write_json("diagonal_log_input.json", {"p": 2, "t": 2,
                                          "matrices": [m.rows() for m in diagonal]})

    # A changed marking which genuinely exercises the curve search.
    scrambled = matrices
    scramble = ("2", "1-", "2", "2")
    for move in scramble:
        scrambled = hopf.hurwitz(scrambled, move)
    searched = hopf.finite_energy(scrambled, 2, 2 + .6j)
    write_json("searched_example.json", searched)
    write_json("searched_input.json", {"p": 2, "t": "2+0.6j",
                                      "matrices": [m.rows() for m in scrambled]})

    omega = hopf.periods(2)
    with (RESULTS / "period_convergence.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["Simpson_panels", "maximum_period_discrepancy_from_AGM"])
        for panels in (4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048):
            approximation = hopf.simpson_periods(2, panels)
            writer.writerow([panels, max(abs(a - b) for a, b in zip(omega, approximation))])

    coefficient = complex(output["coefficient"]["real"], output["coefficient"]["imag"])
    seeds = [1.04, 1.10, 1.19, 1.32, 1.48, 1.65, 1.80, 1.90]
    curves = [trajectory(seed, coefficient) for seed in seeds]
    if not all(closed for _, closed in curves):
        raise ArithmeticError("A plotted regular trajectory did not close within the integration budget.")
    # Compare against halved integration step, an independent closure check.
    refined = [trajectory(seed, coefficient, step=.002, max_steps=40000) for seed in seeds]
    if not all(closed for _, closed in refined):
        raise ArithmeticError("Refined trajectory check failed.")
    draw_figure(curves, coefficient)
    summary = {"coefficient": output["coefficient"],
               "tree_width": output["certificate"]["width"],
               "period_residual": output["real_period_residual"],
               "quadrature_discrepancy": output["independent_quadrature_discrepancy"],
               "closed_plot_trajectories": sum(closed for _, closed in curves),
               "closed_refined_trajectories": sum(closed for _, closed in refined),
               "search_example_status": searched["status"],
               "search_example_certificate": searched.get("certificate")}
    write_json("verification.json", summary)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
