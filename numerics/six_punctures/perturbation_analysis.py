#!/usr/bin/env python3
"""Explain the almost regular grid using symmetry and a quadratic expansion.

Requires NumPy. The symmetry is exact; the Taylor coefficients and residuals
reported here are numerical. No claim is made that the full Hitchin image
has small higher-order terms, or that this quadratic image is an additive
lattice in coefficient space.
"""

import csv
import json
import math
from pathlib import Path

import numpy as np

from lattice_check import coefficients


RESULTS = Path(__file__).resolve().parent / "results"
ZETA = complex(-.5, math.sqrt(3)/2)


def invariants(depths):
    d0, d1, d2 = depths
    return (d0+d1+d2)/3, d0+ZETA*d1+ZETA**2*d2


def outputs(abc):
    a, b, c = abc
    return -(a+c), complex(b, a-c)


def reconstruct(t, b):
    return np.column_stack([(-t+b.imag)/2, b.real, (-t-b.imag)/2])


def main():
    with (RESULTS / "image_points.csv").open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    depths = np.array([[float(row[k]) for k in ("d0", "d1", "d2")] for row in rows])
    abc = np.array([[float(row[k]) for k in ("a", "b", "c")] for row in rows])
    m = depths.mean(axis=1)
    w = depths[:, 0]+ZETA*depths[:, 1]+ZETA**2*depths[:, 2]
    t, b = -(abc[:, 0]+abc[:, 2]), abc[:, 1]+1j*(abc[:, 0]-abc[:, 2])

    matrix_t = np.column_stack([m*m, abs(w)**2])
    matrix_b = np.column_stack([m*w, w.conjugate()**2])
    fit_t = np.linalg.lstsq(matrix_t, t, rcond=None)[0]
    fit_b = np.linalg.lstsq(np.vstack([matrix_b.real, matrix_b.imag]),
                             np.r_[b.real, b.imag], rcond=None)[0]

    t0, _ = outputs(coefficients((1, 1, 1), 512))
    finite_derivatives = []
    for h in (.01, .005):
        tm, bm = outputs(coefficients((1-2*h/3, 1+h/3, 1+h/3), 512))
        tp, bp = outputs(coefficients((1+2*h/3, 1-h/3, 1-h/3), 512))
        finite_derivatives.append(np.array([(tp+tm-2*t0)/(2*h*h),
                                            (bp.real-bm.real)/(2*h),
                                            (bp.real+bm.real)/(2*h*h)]))
    t2, b1, b2 = (4*finite_derivatives[1]-finite_derivatives[0])/3

    def statistics(predicted):
        residual = predicted-abc
        return {"maximum_absolute_coordinate_error": float(abs(residual).max()),
                "relative_RMS_error": float(np.linalg.norm(residual)/np.linalg.norm(abc)),
                "maximum_relative_point_error": float(max(np.linalg.norm(residual, axis=1)/
                                                          np.linalg.norm(abc, axis=1)))}

    fitted = reconstruct(matrix_t@fit_t, matrix_b@fit_b)
    taylor = reconstruct(t0*m*m+t2*abs(w)**2, b1*m*w+b2*w.conjugate()**2)
    by_depth = {tuple(d): q for d, q in zip(depths, abc)}
    cyclic_error, reflection_error = 0., 0.
    for d, q in by_depth.items():
        actual_cyclic = by_depth[(d[1], d[2], d[0])]
        a, v, c = q
        expected_cyclic = np.array([(a-math.sqrt(3)*v+3*c)/4,
                                    math.sqrt(3)*(a-c)/2-v/2,
                                    (3*a+math.sqrt(3)*v+c)/4])
        cyclic_error = max(cyclic_error, float(abs(actual_cyclic-expected_cyclic).max()))
        reflection_error = max(reflection_error,
                               float(abs(by_depth[(d[0], d[2], d[1])]-q[::-1]).max()))

    result = {
        "sample_size": len(rows),
        "coordinates": {"m": "(d0+d1+d2)/3", "w": "d0+zeta*d1+zeta^2*d2; zeta=exp(2 pi i/3)",
                        "T": "-(a+c)", "B": "b+i(a-c)"},
        "exact_cyclic_automorphism": "z -> (z+sqrt(3))/(1-sqrt(3)*z), y -> 8y/(1-sqrt(3)*z)^3",
        "exact_reflection": "z -> 1/z, y -> y/z^3",
        "quadratic_model": {"T": "alpha*m^2+beta*abs(w)^2", "B": "gamma*m*w+delta*conj(w)^2"},
        "fit_to_saved_scan": {"alpha": float(fit_t[0]), "beta": float(fit_t[1]),
                              "gamma": float(fit_b[0]), "delta": float(fit_b[1]),
                              **statistics(fitted)},
        "local_Taylor_model_at_equal_widths": {"alpha": t0, "beta": float(t2),
                                              "gamma": float(b1), "delta": float(b2),
                                              **statistics(taylor)},
        "symmetry_check_max_absolute_error": {"cyclic": cyclic_error, "reflection": reflection_error},
        "scope": "Exact symmetry constraints and numerical low-order approximation for this family; smallness is observed on this sample",
    }
    (RESULTS / "perturbation_analysis.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
