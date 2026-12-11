#!/usr/bin/env python3
"""Exact audits of the ribbon-graph matrices in main.tex.

This checks finite algebraic ingredients, not the analytic realization theorem.
No third-party packages are required.
"""

from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "four_punctures"))
from hopf import Matrix, IDENTITY


def columns(v, w):
    return Matrix(v[0], w[0], v[1], w[1])


def action(a, v):
    return (a.a * v[0] + a.b * v[1], a.c * v[0] + a.d * v[1])


def cycles(perm):
    remaining = set(perm)
    result = []
    while remaining:
        start = min(remaining)
        cycle = [start]
        h = perm[start]
        while h != start:
            cycle.append(h)
            h = perm[h]
        remaining.difference_update(cycle)
        result.append(cycle)
    return result


class Ribbon:
    def __init__(self, vertex_cycles, pairs):
        self.vertices = vertex_cycles
        self.sigma = {
            h: cyc[(j + 1) % len(cyc)]
            for cyc in vertex_cycles for j, h in enumerate(cyc)
        }
        self.previous = {v: k for k, v in self.sigma.items()}
        self.tau = {h: j for a, b in pairs for h, j in [(a, b), (b, a)]}
        self.pairs = pairs
        self.edge = {h: i for i, pair in enumerate(pairs) for h in pair}
        self.flags = {}
        for cyc in vertex_cycles:
            for j, h in enumerate(cyc):
                if len(cyc) % 2 and j == len(cyc) - 1:
                    self.flags[h] = (1, 1)
                else:
                    self.flags[h] = (1, 0) if j % 2 == 0 else (0, 1)
        self.boundaries = cycles({h: self.sigma[self.tau[h]] for h in self.sigma})

    def boundary_data(self, values):
        transports = {}
        for i, (h, k) in enumerate(self.pairs):
            source = columns(self.flags[h], self.flags[self.previous[h]])
            target = columns(self.flags[self.previous[k]], self.flags[k])
            determinant_ratio = source.det() / target.det()
            diagonal = Matrix(1 / Q(values[i]), 0, 0, determinant_ratio * values[i])
            transport = target @ diagonal @ source.inverse()
            assert transport.det() == 1
            transports[h] = transport
            transports[k] = transport.inverse()
        data = []
        for boundary in self.boundaries:
            matrix = IDENTITY
            monomial = Q(1)
            counts = [0] * len(self.pairs)
            for h in boundary:
                matrix = transports[h] @ matrix
                monomial *= values[self.edge[h]]
                counts[self.edge[h]] += 1
            flag = self.flags[self.previous[boundary[0]]]
            image = action(matrix, flag)
            j = 0 if flag[0] else 1
            eigenvalue = image[j] / flag[j]
            assert image == tuple(eigenvalue * z for z in flag)
            sign = eigenvalue / monomial
            assert sign in (-1, 1)
            data.append((counts, sign, matrix, eigenvalue))
        return data


def rank(rows):
    a = [[Q(x) for x in row] for row in rows]
    r = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        scale = a[r][col]
        a[r] = [x / scale for x in a[r]]
        for i in range(len(a)):
            if i != r:
                scale = a[i][col]
                a[i] = [x - scale * y for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def global_rows(graphs, gluings):
    offsets = []
    total = 0
    for graph in graphs:
        offsets.append(total)
        total += len(graph.pairs)
    boundaries = {}
    for i, graph in enumerate(graphs):
        data = graph.boundary_data(list(range(2, 2 + len(graph.pairs))))
        for j, (counts, sign, _, _) in enumerate(data):
            row = [0] * total
            row[offsets[i]:offsets[i] + len(counts)] = counts
            boundaries[i, j] = (row, sign)
    rows, right_signs = [], []
    for left, right in gluings:
        a, sa = boundaries[left]
        b, sb = boundaries[right]
        rows.append([x - y for x, y in zip(a, b)])
        right_signs.append(sb / sa)
    return rows, right_signs


def audit():
    theta = Ribbon([(0, 1, 2), (3, 5, 4)], [(0, 3), (1, 4), (2, 5)])
    dumbbell = Ribbon([(0, 1, 2), (3, 4, 5)], [(0, 1), (2, 3), (4, 5)])
    even = Ribbon([(0, 1, 2, 3)], [(0, 1), (2, 3)])
    for label, graph in [("theta", theta), ("dumbbell", dumbbell), ("even", even)]:
        data = graph.boundary_data(list(range(2, 2 + len(graph.pairs))))
        assert len(data) == 3
        print(label, "boundary monomials:", [(d[0], d[1]) for d in data])

    # A genus-two graph of surfaces: a four-prong pants component and
    # a three-prong pants component, each with a self-cylinder and joined
    # by one cylinder. This permits an irrational relative critical height.
    mixed_gluing = [((0, 0), (1, 0)), ((0, 1), (0, 2)), ((1, 1), (1, 2))]
    mixed_rows, signs = global_rows([even, theta], mixed_gluing)
    assert rank(mixed_rows) == 3
    positive = next(
        v for v in product(range(1, 5), repeat=5)
        if all(dot(row, v) == 0 for row in mixed_rows)
    )
    # Fourth roots of unity already suffice in this example.  Solve the
    # unit equations using exponents modulo four, independently of p.
    roots = next(
        v for v in product(range(4), repeat=5)
        if all(dot(row, v) % 4 == (0 if s == 1 else 2)
               for row, s in zip(mixed_rows, signs))
    )
    print("mixed genus two: rank", rank(mixed_rows), "positive kernel", positive,
          "unit exponents mod 4", roots)

    # Pair corresponding boundaries between the two even components.
    # Unlike a self-cylinder joining their two inner boundaries, these
    # identifications preserve a global choice of square root.
    square_gluing = [((0, j), (1, j)) for j in range(3)]
    square_rows, _ = global_rows([even, even], square_gluing)
    assert rank(square_rows) == 2
    print("square comparison: rank", rank(square_rows), "of", len(square_rows))

    unramified_rows, _ = global_rows([even, even], mixed_gluing)
    assert rank(unramified_rows) == 3
    assert all(dot(row, (1, 1, 1, 1)) == 0 for row in unramified_rows)
    print("nontrivial unramified orientation cover: full rank", rank(unramified_rows))

    # Irrational critical positions cancel from the cylinder translations.
    # In the mixed example the even component has opposite outward signs
    # on its outer boundary and its two inner boundaries. Take an irrational
    # shift a<0, with rational translations 2 and 4. The corresponding
    # positive widths are irrational, while their corrected translations
    # are precisely rational. This is a symbolic coefficient check: pairs
    # (r,s) denote r+s*a.
    shift = (Q(0), Q(1))
    bridge_width = (Q(2), Q(-1))
    self_width = (Q(4), Q(2))
    add = lambda a, b: tuple(x + y for x, y in zip(a, b))
    neg = lambda a: tuple(-x for x in a)
    assert add(bridge_width, shift) == (2, 0)
    assert add(add(self_width, neg(shift)), neg(shift)) == (4, 0)

    # Explicit eigenvalue-matching and cylinder-conjugacy audit at t=2
    # for two theta pieces glued boundary by boundary. The signs agree,
    # so no cyclotomic constants are needed in this example.
    data = theta.boundary_data([Q(2), Q(3), Q(5)])
    flip = Matrix(0, -1, 1, 0)
    diagonal = Matrix(Q(1, 25), 0, 0, Q(25))
    for j, (_, _, matrix, eigenvalue) in enumerate(data):
        h = theta.boundaries[j][0]
        vector = theta.flags[theta.previous[h]]
        other = matrix.trace() - eigenvalue
        a, b, c, d = matrix.a - other, matrix.b, matrix.c, matrix.d - other
        second = (-b, a) if a or b else (-d, c)
        frame = columns(vector, second)
        determinant = frame.det()
        assert determinant
        frame = columns(vector, tuple(x / determinant for x in second))
        assert frame.det() == 1
        assert frame.inverse() @ matrix @ frame == Matrix(eigenvalue, 0, 0, other)
        gluing = frame @ diagonal @ flip @ frame.inverse()
        assert gluing @ matrix @ gluing.inverse() == matrix.inverse()
    print("all exact ribbon and conjugacy audits passed")


if __name__ == "__main__":
    audit()
