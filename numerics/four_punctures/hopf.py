#!/usr/bin/env python3
"""Certified finite-energy examples on P1 - {0, 1, t, infinity}.

Exact rational matrix arithmetic is performed inside Q_p.  Only the elliptic
periods are numerical.  Convention: building edges have length 1, q=4(du)^2
where du here denotes the (1,0) derivative.  See README.md for the marking,
the certificate, and the limits of the implementation.
"""

from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass
from fractions import Fraction as Q
import cmath
import json
import math
from pathlib import Path


@dataclass(frozen=True)
class Matrix:
    a: Q
    b: Q
    c: Q
    d: Q

    def __post_init__(self):
        for name in ("a", "b", "c", "d"):
            object.__setattr__(self, name, Q(getattr(self, name)))

    @classmethod
    def parse(cls, rows):
        if len(rows) != 2 or any(len(row) != 2 for row in rows):
            raise ValueError("Each matrix must have two rows of two entries.")
        return cls(*rows[0], *rows[1])

    def __matmul__(self, other):
        return Matrix(self.a * other.a + self.b * other.c,
                      self.a * other.b + self.b * other.d,
                      self.c * other.a + self.d * other.c,
                      self.c * other.b + self.d * other.d)

    def det(self):
        return self.a * self.d - self.b * self.c

    def trace(self):
        return self.a + self.d

    def inverse(self):
        determinant = self.det()
        if determinant == 0:
            raise ValueError("Singular matrix.")
        return Matrix(self.d / determinant, -self.b / determinant,
                      -self.c / determinant, self.a / determinant)

    def rows(self):
        return [[str(self.a), str(self.b)], [str(self.c), str(self.d)]]


IDENTITY = Matrix(1, 0, 0, 1)
NEGATIVE_IDENTITY = Matrix(-1, 0, 0, -1)


def prime_check(p):
    if isinstance(p, bool) or not isinstance(p, int) or p < 2:
        raise ValueError("p must be a prime integer.")
    if any(p % k == 0 for k in range(2, math.isqrt(p) + 1)):
        raise ValueError("p must be prime.")


def valuation(value, p):
    """v_p on exact rational numbers; v_p(0)=infinity."""
    value = Q(value)
    if value == 0:
        return math.inf
    numerator, denominator = abs(value.numerator), value.denominator
    result = 0
    while numerator % p == 0:
        numerator //= p
        result += 1
    while denominator % p == 0:
        denominator //= p
        result -= 1
    return result


def length(matrix, p):
    """Exact translation length in the unit-edge Bruhat--Tits tree."""
    return int(max(0, -2 * valuation(matrix.trace(), p)))


def validate(matrices, p):
    prime_check(p)
    if len(matrices) != 4:
        raise ValueError("Supply M0, M1, Mt, Minfinity in that order.")
    product = IDENTITY
    for matrix in matrices:
        if matrix.det() != 1:
            raise ValueError("Every matrix must have determinant exactly 1.")
        product = product @ matrix
    if product != IDENTITY:
        raise ValueError("M0 M1 Mt Minfinity must equal I exactly.")


def elliptic_k(parameter):
    """Complete elliptic integral K(m), parameter convention, complex AGM."""
    a, b = 1 + 0j, cmath.sqrt(1 - parameter)
    for _ in range(100):
        a_next = (a + b) / 2
        b_next = cmath.sqrt(a * b)
        if abs(a_next - b_next) > abs(a_next + b_next):
            b_next = -b_next
        if abs(a_next - b_next) <= 3e-16 * abs(a_next):
            return math.pi / (2 * a_next)
        a, b = a_next, b_next
    raise ArithmeticError("Complex AGM did not converge.")


def periods(t):
    """Periods of dz/y on y^2=z(z-1)(z-t), continued from real t>1."""
    t = complex(t)
    if not math.isfinite(t.real) or not math.isfinite(t.imag):
        raise ValueError("t must be finite.")
    if t.imag == 0 and t.real <= 1:
        raise ValueError("This marking uses t in C minus (-infinity,1].")
    factor = 4 / cmath.sqrt(t)
    return factor * elliptic_k(1 / t), 1j * factor * elliptic_k(1 - 1 / t)


def period_coefficient(t, core, width):
    """q=C dz^2/R; vertical core is r*A+s*B and cylinder width is width."""
    r, s = core
    if math.gcd(r, s) != 1 or width <= 0:
        raise ValueError("The core must be primitive and width positive.")
    omega_a, omega_b = periods(t)
    target_a, target_b = -2 * width * s, 2 * width * r
    # Re(c Omega)=Re(c) Re(Omega)-Im(c) Im(Omega).
    determinant = omega_a.imag * omega_b.real - omega_a.real * omega_b.imag
    if abs(determinant) < 1e-14 * abs(omega_a) * abs(omega_b):
        raise ArithmeticError("Ill-conditioned period basis.")
    x = (-target_a * omega_b.imag + target_b * omega_a.imag) / determinant
    y = (omega_a.real * target_b - omega_b.real * target_a) / determinant
    c = complex(x, y)
    residual = max(abs((c * omega_a).real - target_a),
                   abs((c * omega_b).real - target_b))
    return c * c, c, (omega_a, omega_b), (target_a, target_b), residual


def simpson_periods(t, panels=2048):
    """Independent composite Simpson quadrature, not the AGM algorithm."""
    if panels <= 0 or panels % 2:
        raise ValueError("Use a positive even number of panels.")
    t = complex(t)

    def k_integral(m):
        step = (math.pi / 2) / panels
        total = 0j
        for j in range(panels + 1):
            weight = 1 if j in (0, panels) else 4 if j % 2 else 2
            total += weight / cmath.sqrt(1 - m * math.sin(j * step) ** 2)
        return total * step / 3

    factor = 4 / cmath.sqrt(t)
    return factor * k_integral(1 / t), 1j * factor * k_integral(1 - 1 / t)


# Hurwitz moves (A,B)->(B,B^-1 A B), and their actions on the homology of
# the branched elliptic double cover. Columns are the new cycles in the old
# (A-cycle, B-cycle) basis. These also specify our topological marking.
HOMOLOGY = {
    "1": ((1, -1), (0, 1)), "1-": ((1, 1), (0, 1)),
    "2": ((1, 0), (1, 1)), "2-": ((1, 0), (-1, 1)),
}


def int_product(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def hurwitz(matrices, move):
    if move not in HOMOLOGY:
        raise ValueError("Hurwitz moves are 1, 1-, 2, 2-.")
    i = int(move[0]) - 1
    a, b = matrices[i:i + 2]
    result = list(matrices)
    if move.endswith("-"):
        result[i:i + 2] = [a @ b @ a.inverse(), a]
    else:
        result[i:i + 2] = [b, b.inverse() @ a @ b]
    return tuple(result)


def character(matrices):
    a, b, c, d = matrices
    return tuple(m.trace() for m in (a, b, c, d, a @ b, a @ c, b @ c))


def bounded(matrices, p):
    # The seven traces generate the trace algebra of F3, with tr(ABC)=tr(D).
    return all(valuation(value, p) >= 0 for value in character(matrices))


def balanced_certificate(matrices, p):
    """Sufficient exact certificate for the {0,1}|{t,infinity} cylinder.

    AB and CD elliptic; all four cross products have the same positive
    translation length L. The four fixed subtrees then have a common gap
    of length L/2, with each peripheral moving its incident gap direction.
    """
    a, b, c, d = matrices
    if length(a @ b, p) != 0 or length(c @ d, p) != 0:
        return None
    cross = [length(x @ y, p) for x in (a, b) for y in (c, d)]
    if cross[0] > 0 and len(set(cross)) == 1:
        return {"width": cross[0] // 2, "within_pair_lengths": [0, 0],
                "cross_product_lengths": cross,
                "reduced_matrices": [matrix.rows() for matrix in matrices]}
    return None


def search_certificate(matrices, p, max_nodes=3000, max_depth=8):
    queue = deque([(tuple(matrices), ((1, 0), (0, 1)), ())])
    seen = {character(matrices)}
    visited = 0
    while queue and visited < max_nodes:
        current, homology, moves = queue.popleft()
        visited += 1
        certificate = balanced_certificate(current, p)
        if certificate is not None:
            core = (homology[0][0], homology[1][0])
            if core[0] < 0 or (core[0] == 0 and core[1] < 0):
                core = (-core[0], -core[1])
            certificate.update(core=list(core), moves=list(moves),
                               examined_states=visited)
            return certificate, visited
        if len(moves) == max_depth:
            continue
        for move in HOMOLOGY:
            following = hurwitz(current, move)
            key = character(following)
            if key in seen:
                continue
            seen.add(key)
            queue.append((following, int_product(homology, HOMOLOGY[move]),
                          moves + (move,)))
    return None, visited


def complex_json(value):
    return {"real": value.real, "imag": value.imag}


def finite_energy(matrices, p, t, max_nodes=3000, max_depth=8):
    validate(matrices, p)
    periods(t)  # Also validate the cross-ratio and marking domain.
    peripheral = [length(matrix, p) for matrix in matrices]
    result = {"mode": "finite_energy", "p": p, "t": complex_json(complex(t)),
              "normalization": "unit edges; q=4(partial u)^2",
              "peripheral_translation_lengths": peripheral,
              "matrix_entries": "exact rationals embedded in Q_p"}
    if any(peripheral):
        result.update(status="requires_end_data",
                      message="A peripheral is hyperbolic: finite energy is impossible. "
                              "Choose end asymptotics for an infinite-energy solver, "
                              "or use the implemented diagonal logarithmic mode.")
        return result
    if bounded(matrices, p):
        result.update(status="bounded", coefficient=complex_json(0j))
        return result
    certificate, examined = search_certificate(matrices, p, max_nodes, max_depth)
    if certificate is None:
        result.update(status="search_exhausted", examined_states=examined,
                      message="No certificate found within the search budget. "
                              "This is not a nonexistence result.")
        return result
    coefficient, root, omega, target, residual = period_coefficient(
        t, certificate["core"], certificate["width"])
    quadrature = simpson_periods(t)
    discrepancy = max(abs(x - y) for x, y in zip(omega, quadrature))
    result.update(status="certified_cylinder", certificate=certificate,
                  differential="q = C dz^2 / [z(z-1)(z-t)]",
                  coefficient=complex_json(coefficient),
                  square_root_coefficient=complex_json(root),
                  elliptic_periods=[complex_json(x) for x in omega],
                  real_period_targets=list(target),
                  real_period_residual=residual,
                  independent_quadrature_discrepancy=discrepancy)
    return result


def diagonal_logarithmic(matrices, p, t, radial=None):
    """Exact formula from diagonal monodromy; radial residues are extra data.

    radial[j]=Re(residue of sqrt(q)), for j=0,1,t. The default is zero
    radial drift. Imaginary residues are fixed by the signed translations.
    """
    validate(matrices, p)
    if complex(t) in (0, 1):
        raise ValueError("The punctures must be distinct.")
    if any(matrix.b or matrix.c for matrix in matrices):
        raise ValueError("Logarithmic mode currently requires diagonal matrices.")
    if radial is not None and (len(radial) != 3 or
                               any(not math.isfinite(float(x)) for x in radial)):
        raise ValueError("Supply three finite real radial residues.")
    n = [valuation(matrix.a, p) for matrix in matrices]
    radial = [0, 0, 0] if radial is None else list(map(float, radial))
    residues = [complex(a, -k / math.pi) for a, k in zip(radial, n[:3])]
    residues.append(-sum(residues))
    return {"status": "explicit_diagonal", "mode": "logarithmic",
            "p": p, "t": complex_json(complex(t)),
            "normalization": "unit edges; q=4(partial u)^2",
            "signed_apartment_translations": [2 * k for k in n],
            "radial_drift": radial,
            "square_root_residues": [complex_json(x) for x in residues],
            "double_pole_coefficients": [complex_json(x * x) for x in residues],
            "differential": "q = [r0/z + r1/(z-1) + rt/(z-t)]^2 dz^2",
            "end_convention": "radial residues are additional asymptotic data; "
                              "the default is zero radial drift"}


def nonabelian_example(p=2, width=1):
    if width < 1 or not isinstance(width, int):
        raise ValueError("Use a positive integral width.")
    # At p=2, R has no fixed direction at its fixed vertex: its reduction
    # cycles all three elements of P1(F2). Its conjugate fixes a vertex
    # width edges away. Other p are allowed; the certificate checks them.
    r = Matrix(0, -1, 1, -1)
    g = Matrix(p ** width, 0, 0, 1)
    s = g @ r @ g.inverse()
    return (r, r.inverse(), s, s.inverse())


def diagonal_example(p=2, exponents=(1, -1, 1, -1)):
    if len(exponents) != 4 or sum(exponents) != 0:
        raise ValueError("Four integer exponents summing to zero are required.")
    return tuple(Matrix(Q(p) ** n, 0, 0, Q(p) ** (-n)) for n in exponents)


def parse_complex(value):
    if isinstance(value, dict):
        return complex(value["real"], value["imag"])
    return complex(value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="JSON containing p, t, and matrices")
    parser.add_argument("--mode", choices=["finite-energy", "diagonal-log"],
                        default="finite-energy")
    parser.add_argument("--p", type=int, default=2)
    parser.add_argument("--t", type=complex, default=2)
    parser.add_argument("--width", type=int, default=1)
    parser.add_argument("--max-nodes", type=int, default=3000)
    parser.add_argument("--max-depth", type=int, default=8)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.input:
        data = json.loads(args.input.read_text())
        p, t = data["p"], parse_complex(data["t"])
        matrices = tuple(Matrix.parse(x) for x in data["matrices"])
        radial = data.get("radial_residues")
    else:
        p, t, radial = args.p, args.t, None
        prime_check(p)
        matrices = (nonabelian_example(p, args.width)
                    if args.mode == "finite-energy" else diagonal_example(p))
    if args.mode == "finite-energy":
        result = finite_energy(matrices, p, t, args.max_nodes, args.max_depth)
    else:
        result = diagonal_logarithmic(matrices, p, t, radial)
    result["input_matrices"] = [x.rows() for x in matrices]
    serialized = json.dumps(result, indent=2, allow_nan=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(serialized)
    print(serialized, end="")


if __name__ == "__main__":
    main()
