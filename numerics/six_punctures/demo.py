#!/usr/bin/env python3
"""Compute a genus-two image sample and plot the motion of its zeros."""

import csv
import html
import itertools
import json
import math
from pathlib import Path

import tripod


ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"


def figure(samples, asymmetric):
    width, height = 1320, 800
    rects = [(85, 170, 625, 645), (730, 170, 1250, 645)]
    left_points = []
    for sample in samples:
        u, v = sample["zeros"][0]
        left_points.append((u, v))
    # Fixed limits make reruns comparable.
    def left(u, v):
        return 85 + (u + .7) / 1.4 * 540, 645 - (v - .45) / 1.35 * 475
    def right(z):
        return 730 + (z.real + 6.1) / 8.5 * 520, 407.5 - z.imag * (520/8.5)
    lines = [[], []]
    circles = []
    texts = []
    def label(x, y, value, size=17, color="#334155"):
        texts.append((x, y, value, size, color))
    label(70, 45, "Actual Hitchin-image points on a compact genus-two curve", 27)
    label(70, 80, "X: y^2 = z(z^2-3)(z^2-1/3);    q = (a z^2 + b z + c) dz^2/y^2", 21)
    label(85, 135, "Moving zeros as tree-depth ratios change", 21)
    label(730, 135, "Three saddle connections for depths (5,4,3)", 21)
    for x in (-.6, -.3, 0, .3, .6):
        px, _ = left(x, 1)
        lines[0].append(([(px, 170), (px, 645)], "#e2e8f0", 1))
        label(px-10, 670, str(x), 14, "#64748b")
    for y in (.6, .9, 1.2, 1.5, 1.8):
        _, py = left(0, y)
        lines[0].append(([(85, py), (625, py)], "#e2e8f0", 1))
        label(44, py+5, str(y), 14, "#64748b")
    for x in (-6, -4, -2, 0, 2):
        px, _ = right(complex(x, 0))
        lines[1].append(([(px, 170), (px, 645)], "#e2e8f0", 1))
        label(px-7, 670, str(x), 14, "#64748b")
    for y in (-3, -2, -1, 0, 1, 2, 3):
        _, py = right(complex(0, y))
        lines[1].append(([(730, py), (1250, py)], "#e2e8f0", 1))
    for sample in samples:
        u, v = sample["zeros"][0]
        x, y = left(u, v)
        ratio = sample["depths"][0] / sum(sample["depths"])
        color = f"#{int(40+200*ratio):02x}{int(140-80*ratio):02x}c0"
        circles.append((x, y, 4.3, color, color))
    for zero, text, dx, dy in [((0, 1), "(1,1,1)", 8, -14),
                               (asymmetric["zeros"][0], "(5,4,3)", 8, -12)]:
        x, y = left(*zero)
        circles.append((x, y, 6, "#ef6b45", "#9a3412"))
        label(x+dx, y+dy, text, 16, "#9a3412")
    for curve, color in zip(tripod.critical_trajectories(asymmetric["parameters"]),
                            ("#2563eb", "#059669", "#e46735")):
        points, reached = curve
        if not reached:
            raise ArithmeticError("A plotted saddle connection failed.")
        lines[1].append(([right(z) for z in points], color, 3))
    for pole in tripod.POLES:
        x, y = right(complex(pole))
        circles.append((x, y, 3.5, "#fafcff", "#475569"))
    for u, v in asymmetric["zeros"]:
        x, y = right(complex(u, v))
        circles.append((x, y, 5.5, "#ef6b45", "#9a3412"))
    label(85, 702, "Re(zero)", 16)
    label(85, 727, "Each dot shows the projection of two simple zeros on X.", 17)
    label(85, 752, "Their conjugate partners lie in the lower half-plane.", 17)
    label(730, 702, "All three curves join the upper zero to its conjugate.", 17)
    label(730, 727, "Hollow points are branch points of X -> P1.", 17)
    label(730, 752, "Numerical integration checks the theta-graph chamber.", 17)

    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">',
             '<rect width="100%" height="100%" fill="#fafcff"/>', '<defs>']
    for i, (x0, y0, x1, y1) in enumerate(rects):
        parts.append(f'<clipPath id="p{i}"><rect x="{x0}" y="{y0}" '
                     f'width="{x1-x0}" height="{y1-y0}"/></clipPath>')
    parts.append('</defs>')
    for i, panel in enumerate(lines):
        parts.append(f'<g clip-path="url(#p{i})">')
        for points, color, thickness in panel:
            coordinates = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
            parts.append(f'<polyline points="{coordinates}" fill="none" stroke="{color}" '
                         f'stroke-width="{thickness}"/>')
        parts.append('</g>')
    for x, y, radius, fill, border in circles:
        parts.append(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}" '
                     f'stroke="{border}"/>')
    for x, y, text, size, color in texts:
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
                     f'font-family="Arial,sans-serif">{html.escape(text)}</text>')
    parts.append('</svg>')
    (RESULTS / "image_points.svg").write_text("\n".join(parts))
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        return
    image = Image.new("RGB", (width, height), "#fafcff")
    for rect, panel in zip(rects, lines):
        layer = Image.new("RGB", (width, height), "#fafcff")
        draw = ImageDraw.Draw(layer)
        for points, color, thickness in panel:
            draw.line(points, fill=color, width=thickness)
        image.paste(layer.crop(rect), rect[:2])
    draw = ImageDraw.Draw(image)
    for x, y, r, fill, border in circles:
        draw.ellipse((x-r, y-r, x+r, y+r), fill=fill, outline=border, width=1)
    for x, y, text, size, color in texts:
        for path in ("/System/Library/Fonts/Supplemental/Arial.ttf",
                     "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
            if Path(path).exists():
                font = ImageFont.truetype(path, size)
                break
        else:
            font = ImageFont.load_default(size=size)
        draw.text((x, y), text, fill=color, font=font, anchor="ls")
    image.save(RESULTS / "image_points.png")


def main():
    RESULTS.mkdir(exist_ok=True)
    symmetric = tripod.compute((1, 1, 1))
    asymmetric = tripod.compute((5, 4, 3))
    for name, value in (("symmetric", symmetric), ("asymmetric", asymmetric)):
        (RESULTS / f"{name}.json").write_text(json.dumps(value, indent=2) + "\n")
    samples, failures, seen = [], [], set()
    for depths in itertools.product(range(3, 7), repeat=3):
        divisor = math.gcd(*depths)
        normalized = tuple(d//divisor for d in depths)
        if normalized in seen:
            continue
        seen.add(normalized)
        try:
            samples.append(tripod.compute(depths, panels=128))
        except ArithmeticError as error:
            failures.append({"depths": depths, "error": str(error)})
    with (RESULTS / "image_points.csv").open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["d0", "d1", "d2", "a", "b", "c", "upper_zero_real",
                         "upper_zero_imag", "width_refinement_error"])
        for result in samples:
            writer.writerow(result["depths"] + list(result["coefficients"].values()) +
                            result["zeros"][0] + [result["quadrature_refinement_error"]])
    figure(samples, asymmetric)
    summary = {"tested_projective_depth_ratios": len(seen),
               "computed_and_trajectory_checked": len(samples),
               "failures": failures,
               "maximum_width_refinement_error": max(s["quadrature_refinement_error"] for s in samples),
               "symmetric_zeros": symmetric["zeros"],
               "asymmetric_zeros": asymmetric["zeros"],
               "scope": "A real three-parameter family of actual compact genus-two representations; "
                        "not the full Hitchin image. Numerical checks are not interval certificates."}
    (RESULTS / "scan_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
