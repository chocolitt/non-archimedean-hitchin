#!/usr/bin/env python3
"""Compact genus-two image points from integral real periods of one-forms.

Normalization: unit tree edges, q=4(partial u)^2. The character with integer
periods n sends gamma to diag(p^n(gamma),p^-n(gamma)). Its harmonic differential
is omega^2, where Re(period omega)=2n.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from tripod import POLES, linear_solve, prime_check, quadrature_grid


def periods(panels=512):
    """Periods of dz/y,z dz/y on four consecutive branch-interval cycles.

    The cycles lift [p_j,p_{j+1}] to one sheet and return on the other,
    j=0,1,2,3. They form an integral H_1 basis (their intersection graph is
    the four-vertex chain, whose alternating intersection matrix has det 1).
    Orient each cycle so its dz/y period is positive real or positive
    imaginary. For z=a+(b-a)sin^2(theta), the two endpoint square roots cancel.
    """
    result = []
    for j in range(4):
        a, b = POLES[j:j+2]
        values = [0., 0.]
        for sine2, weight in quadrature_grid(panels):
            z = a + (b-a)*sine2
            remaining = 1.
            for k, pole in enumerate(POLES):
                if k not in (j, j+1):
                    remaining *= z-pole
            integrand = 4 / abs(remaining)**.5
            values[0] += weight*integrand
            values[1] += weight*z*integrand
        phase = 1 if j % 2 == 0 else 1j
        result.append(tuple(phase*x for x in values))
    return result


def one_form(character, panels=512):
    if len(character) != 4 or any(isinstance(n, bool) or not isinstance(n, int)
                                  for n in character):
        raise ValueError("Four integral character values are required.")
    matrix = [[x.real, -x.imag, y.real, -y.imag] for x, y in periods(panels)]
    r0, i0, r1, i1 = linear_solve(matrix, [2*n for n in character])
    return complex(r0, i0), complex(r1, i1)


def compute(character=(1, 1, 0, 0), p=2, panels=512):
    prime_check(p)
    c0, c1 = one_form(character, panels)
    coefficients = (c1*c1, 2*c0*c1, c0*c0)
    refined = [c0*x+c1*y for x, y in periods(2*panels)]
    error = max(abs(value.real-2*n) for value, n in zip(refined, character))
    if error > 1e-9*max(1, *map(abs, character)):
        raise ArithmeticError("The refined real-period check failed.")
    pair = lambda z: [z.real, z.imag]
    return {
        "curve": "y^2=z(z^2-3)(z^2-1/3)",
        "normalization": "unit tree edges; q=4(partial u)^2=omega^2",
        "prime": p,
        "homology_basis": "lifts of consecutive finite branch intervals, oriented for positive real/imaginary dz/y periods",
        "integer_character": list(character),
        "one_form": {"c0": pair(c0), "c1": pair(c1)},
        "coefficients": dict(zip(("a", "b", "c"), map(pair, coefficients))),
        "refined_periods": list(map(pair, refined)),
        "maximum_real_period_error": error,
        "spectral_discriminant_absolute_error": abs(coefficients[1]**2-4*coefficients[0]*coefficients[2]),
        "representation": "gamma maps to diag(p^n(gamma),p^-n(gamma)); n has the four stated basis values",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--character", nargs=4, type=int, default=(1, 1, 0, 0))
    parser.add_argument("--p", type=int, default=2)
    parser.add_argument("--panels", type=int, default=512)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = compute(tuple(args.character), args.p, args.panels)
    serialized = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(serialized)
    else:
        print(serialized, end="")


if __name__ == "__main__":
    main()
