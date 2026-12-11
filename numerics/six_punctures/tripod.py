#!/usr/bin/env python3
"""A three-parameter family of actual tree actions and their Hopf differentials.

Domain: P1 minus {-sqrt(3),-1/sqrt(3),0,1/sqrt(3),sqrt(3),infinity}.
Target: the unit-edge Bruhat--Tits tree. This computes a real slice of the
three-complex-dimensional finite-energy Hitchin base, not its full image.
"""

from __future__ import annotations

import argparse
import cmath
from functools import lru_cache
import json
import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "four_punctures"))
from hopf import IDENTITY, NEGATIVE_IDENTITY, Matrix, length, prime_check  # noqa: E402


SQRT3 = math.sqrt(3)
POLES = (-SQRT3, -1 / SQRT3, 0., 1 / SQRT3, SQRT3)
PAIR_ENDPOINTS = (0, 2, 4)


def denominator(z):
    return z * (z * z - 3) * (z * z - 1 / 3)


def representation(depths, p=2):
    """Three inverse pairs of projective half-turns, at three tripod leaves."""
    prime_check(p)
    if len(depths) != 3 or any(isinstance(d, bool) or not isinstance(d, int) or d < 1
                               for d in depths):
        raise ValueError("Three positive integral tree depths are required.")
    d0, d1, d2 = depths
    r = Matrix(0, -1, 1, 0)
    h = Matrix(1, 0, 1, 1)
    # These rays start in the distinct link directions 0, infinity, and 1.
    frames = (Matrix(p ** d0, 0, 0, 1), Matrix(1, 0, 0, p ** d1),
              h @ Matrix(1, 0, 0, p ** d2))
    rotations = [g @ r @ g.inverse() for g in frames]
    result = tuple(x for r in rotations for x in (r, r.inverse()))
    product = IDENTITY
    for matrix in result:
        if matrix.det() != 1:
            raise ArithmeticError("Representation lost its SL2 normalization.")
        product = product @ matrix
    if product != IDENTITY:
        raise ArithmeticError("Peripheral product is not I.")
    return result


def tree_certificate(matrices, depths, p):
    if len(matrices) != 6:
        raise ValueError("Six peripheral matrices are required.")
    for i in range(3):
        a, b = matrices[2*i:2*i+2]
        if a @ b != IDENTITY or a @ a != NEGATIVE_IDENTITY:
            raise ArithmeticError("The inverse-pair/projective-half-turn certificate failed.")
    cross = {}
    for i in range(3):
        for j in range(i + 1, 3):
            values = [length(a @ b, p) for a in matrices[2*i:2*i+2]
                      for b in matrices[2*j:2*j+2]]
            expected = 2 * (depths[i] + depths[j])
            if any(value != expected for value in values):
                raise ArithmeticError("The exact tripod-distance certificate failed.")
            cross[f"{i},{j}"] = values
    return {"peripheral_lengths": [length(m, p) for m in matrices],
            "leaf_distances": {f"{i},{j}": depths[i] + depths[j]
                               for i in range(3) for j in range(i + 1, 3)},
            "cross_product_lengths": cross,
            "branch_depths": list(depths),
            "distinct_central_directions": ["0", "infinity", "1"]}


def compact_word_holonomy(labels, free_generators):
    """Holonomy of an even meridian-label word on the compact genus-two cover.

    The six sphere meridians have labels 0,0,1,1,2,2; inverse meridians have
    the same label in the projective involution quotient. This rule factors
    through every branch-meridian-square relation, as required to fill in
    the six branch points upstairs.
    """
    if len(labels) % 2 or any(label not in (0, 1, 2) for label in labels):
        raise ValueError("Supply an even word of labels 0,1,2.")
    generators = (IDENTITY,) + tuple(free_generators)
    result = IDENTITY
    for i, j in zip(labels[::2], labels[1::2]):
        result = result @ generators[i].inverse() @ generators[j]
    return result


@lru_cache(maxsize=12)
def quadrature_grid(panels):
    if panels <= 0 or panels % 2:
        raise ValueError("An even positive panel count is required.")
    step = math.pi / (2 * panels)
    return tuple((math.sin(k * step) ** 2,
                  step / 3 * (1 if k in (0, panels) else 4 if k % 2 else 2))
                 for k in range(panels + 1))


def signed_integrals(u, v, panels=256):
    """Integral of sqrt(q) from the upper zero to one pole of each pair.

    Here q=-[(z-u)^2+v^2] dz^2/D(z), before its positive scale is inserted.
    For endpoint p_j set z=zeta+(p_j-zeta)sin(theta)^2. Factoring the square
    roots cancels both endpoint singularities analytically, so Simpson
    quadrature sees a smooth integrand. The three real parts have signs +,-,+
    in the theta-graph chamber containing (u,v)=(0,1).
    """
    if v <= 0 or not math.isfinite(u + v):
        raise ValueError("The upper zero must have positive imaginary part.")
    zeta = complex(u, v)
    integrals = []
    for j in PAIR_ENDPOINTS:
        d = POLES[j] - zeta
        total = 0j
        for sine2, weight in quadrature_grid(panels):
            z = zeta + d * sine2
            divisor = 1 + 0j
            for index, pole in enumerate(POLES):
                if index != j:
                    divisor *= cmath.sqrt(z - pole)
            total += weight * 2 * d * sine2 * cmath.sqrt(z - zeta.conjugate()) / divisor
        integrals.append(total)
    return tuple(integrals)


def widths(parameters, panels=256):
    log_scale, u, log_v = parameters
    scale, v = math.exp(log_scale), math.exp(log_v)
    integrals = signed_integrals(u, v, panels)
    return tuple(scale * integral.real * sign
                 for integral, sign in zip(integrals, (1, -1, 1)))


def linear_solve(matrix, rhs):
    n = len(rhs)
    augmented = [list(row) + [value] for row, value in zip(matrix, rhs)]
    for j in range(n):
        pivot = max(range(j, n), key=lambda k: abs(augmented[k][j]))
        augmented[j], augmented[pivot] = augmented[pivot], augmented[j]
        value = augmented[j][j]
        if abs(value) < 1e-14:
            raise ArithmeticError("Singular period Jacobian.")
        augmented[j] = [x / value for x in augmented[j]]
        for k in range(n):
            if k != j:
                value = augmented[k][j]
                augmented[k] = [a - value*b for a, b in zip(augmented[k], augmented[j])]
    return [row[-1] for row in augmented]


def solve_widths(target, panels=256, initial=None):
    if len(target) != 3 or any(not math.isfinite(t) or t <= 0 for t in target):
        raise ValueError("Three positive finite widths are required.")
    if initial is None:
        symmetric = widths((0., 0., 0.), panels)[0]
        initial = (math.log(sum(target) / (3 * symmetric)), 0., 0.)
    parameters = list(initial)
    history = []
    for iteration in range(50):
        value = widths(parameters, panels)
        residual = [a - b for a, b in zip(value, target)]
        error = max(map(abs, residual)) / max(target)
        history.append(error)
        if error < 2e-12:
            return parameters, history
        columns = []
        for j in range(3):
            step = 1e-5 * max(1, abs(parameters[j]))
            plus, minus = parameters.copy(), parameters.copy()
            plus[j] += step
            minus[j] -= step
            columns.append([(a - b) / (2 * step) for a, b in
                            zip(widths(plus, panels), widths(minus, panels))])
        delta = linear_solve(list(zip(*columns)), residual)
        for damping in (1, .5, .25, .125, .0625, .03125, .015625):
            trial = [x - damping*d for x, d in zip(parameters, delta)]
            try:
                candidate = widths(trial, panels)
            except (ValueError, OverflowError, ZeroDivisionError):
                continue
            trial_error = max(abs(a - b) for a, b in zip(candidate, target)) / max(target)
            if trial_error < error:
                parameters = trial
                break
        else:
            raise ArithmeticError("Period solve left the controlled theta chamber; no result returned.")
    raise ArithmeticError("Period solve did not converge; no result returned.")


def q_value(z, parameters):
    log_scale, u, log_v = parameters
    return -math.exp(2*log_scale) * ((z-u)**2 + math.exp(2*log_v)) / denominator(z)


def critical_trajectories(parameters, step=.004, max_steps=50000):
    """Numerical check of the three saddle connections between the two zeros.

    This is a numerical check, not an interval-certified proof. Integration
    is independent of the path integrals used in the Newton solve.
    """
    _, u, log_v = parameters
    v = math.exp(log_v)
    zero, other = complex(u, v), complex(u, -v)
    q_prime = -2j*v / denominator(zero)  # positive scale does not change directions
    curves = []
    for k in range(3):
        angle = (math.pi - cmath.phase(q_prime) + 2*k*math.pi) / 3
        direction = cmath.exp(1j * angle)
        z = zero + 1e-5 * min(1, v) * direction
        points = [zero, z]
        reached = False

        def tangent(point, previous):
            velocity = 1j / cmath.sqrt(q_value(point, parameters))
            velocity /= abs(velocity)
            return velocity if (velocity * previous.conjugate()).real >= 0 else -velocity

        for _ in range(max_steps):
            if abs(z - other) < 2e-4 * min(1, v):
                points.append(other)
                reached = True
                break
            separation = min(abs(z - pole) for pole in POLES)
            if separation < 1e-6 or abs(z) > 100:
                break
            dt = min(step, .12 * min(abs(z-zero), abs(z-other), separation))
            a = tangent(z, direction)
            b = tangent(z + dt*a/2, a)
            c = tangent(z + dt*b/2, b)
            d = tangent(z + dt*c, c)
            z += dt*(a + 2*b + 2*c + d)/6
            direction = d
            points.append(z)
        curves.append((points, reached))
    return curves


def compute(depths=(1, 1, 1), p=2, panels=256, check_trajectories=True):
    matrices = representation(depths, p)
    certificate = tree_certificate(matrices, depths, p)
    parameters, history = solve_widths(depths, panels)
    scale, u, v = math.exp(parameters[0]), parameters[1], math.exp(parameters[2])
    coefficients = [-scale**2, 2*scale**2*u, -scale**2*(u*u + v*v)]
    refined_widths = widths(parameters, 2*panels)
    refinement_error = max(abs(a-b) for a, b in zip(refined_widths, depths))
    if refinement_error > 2e-8 * max(depths):
        raise ArithmeticError("Quadrature refinement failed; no result returned.")
    trajectory_checks = None
    if check_trajectories:
        curves = critical_trajectories(parameters)
        trajectory_checks = [reached for _, reached in curves]
        if not all(trajectory_checks):
            raise ArithmeticError("Three saddle connections were not verified numerically; no result returned.")
    free_generators = (matrices[0] @ matrices[2], matrices[0] @ matrices[4])
    real_periods = [0., 0., 0., 2*refined_widths[0], -2*refined_widths[1], 2*refined_widths[2]]
    return {"status": "computed_in_theta_chamber",
            "scope": "explicit inverse-pair tripod family; real coefficient slice",
            "p": p, "depths": list(depths), "finite_punctures": list(POLES),
            "sixth_puncture": "infinity",
            "normalization": "unit tree edges; q=4(partial u)^2",
            "differential": "q=(a z^2+b z+c) dz^2/[z(z^2-3)(z^2-1/3)]",
            "coefficients": dict(zip(("a", "b", "c"), coefficients)),
            "zeros": [[u, v], [u, -v]],
            "parameters": parameters,
            "refined_widths": list(refined_widths),
            "quadrature_refinement_error": refinement_error,
            "newton_relative_residual_history": history,
            "saddle_connection_checks": trajectory_checks,
            "auxiliary_genus_three_period_check": {
                "real_periods": real_periods,
                "basis": "Three cycles around paired real cuts (purely imaginary periods), "
                         "and three doubled paths from the upper zero to a pole in each pair.",
                "maximum_distance_from_2Z": max(abs(x-2*round(x/2)) for x in real_periods)},
            "exact_tree_certificate": certificate,
            "input_matrices": [m.rows() for m in matrices],
            "compact_genus_two": {
                "curve": "X: y^2=z(z^2-3)(z^2-1/3)",
                "holomorphic_differential": "q_X=(a z^2+b z+c) dz^2/y^2",
                "Schottky_generators": [g.rows() for g in free_generators],
                "lift_rule": "For an even meridian-label word i1,...,i2k with "
                             "labels 0,0,1,1,2,2, map each pair (i,j) to G_i^-1 G_j, "
                             "where G_0=I and G_1,G_2 are these two generators. "
                             "This kills every branch-meridian square.",
                "simple_zeros_on_X": 4,
                "spectral_genus": 5}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depths", nargs=3, type=int, default=(1, 1, 1))
    parser.add_argument("--p", type=int, default=2)
    parser.add_argument("--panels", type=int, default=256)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = compute(tuple(args.depths), args.p, args.panels)
    serialized = json.dumps(result, indent=2, allow_nan=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(serialized)
    print(serialized, end="")


if __name__ == "__main__":
    main()
