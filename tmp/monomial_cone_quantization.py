"""Exact first-order quantization tests for the degree-n monomial cones.

No external algebra package is needed. All calculations use rational numbers.
The basis is constructed from the finite projection, not assumed in advance.
Run with --max-n N; --detail n,j prints matrices for a selected character.
"""

from fractions import Fraction as Q
from argparse import ArgumentParser
from math import gcd, lcm
from functools import reduce
import json


def add(p, q, scale=Q(1)):
    ans = p.copy()
    for k, v in q.items():
        ans[k] = ans.get(k, Q(0)) + scale * v
        if not ans[k]:
            del ans[k]
    return ans


def mul(p, q):
    ans = {}
    for a, va in p.items():
        for b, vb in q.items():
            k = tuple(x + y for x, y in zip(a, b))
            ans[k] = ans.get(k, Q(0)) + va * vb
    return {k: v for k, v in ans.items() if v}


def power(p, n):
    ans = {(0,): Q(1)}
    for _ in range(n):
        ans = mul(ans, p)
    return ans


def derivative(p, axis):
    ans = {}
    for k, v in p.items():
        if k[axis]:
            kk = list(k)
            kk[axis] -= 1
            ans[tuple(kk)] = v * k[axis]
    return ans


def vector(p, degree):
    return [p.get((i,), Q(0)) for i in range(degree + 1)]


def invert_columns(cols):
    n = len(cols)
    assert all(len(col) == n for col in cols)
    a = [[cols[k][i] for k in range(n)] + [Q(i == k) for k in range(n)]
         for i in range(n)]
    for k in range(n):
        pivot = next(i for i in range(k, n) if a[i][k])
        a[k], a[pivot] = a[pivot], a[k]
        c = a[k][k]
        a[k] = [x / c for x in a[k]]
        for i in range(n):
            if i != k and a[i][k]:
                c = a[i][k]
                a[i] = [x - c * y for x, y in zip(a[i], a[k])]
    return [row[n:] for row in a]


def matvec(a, v):
    return [sum(x * y for x, y in zip(row, v)) for row in a]


def empty_matrix(n):
    return [[{} for _ in range(n)] for _ in range(n)]


def commutator(a, b):
    n = len(a)
    ans = empty_matrix(n)
    for i in range(n):
        for j in range(n):
            for k in range(n):
                ans[i][j] = add(ans[i][j], mul(a[i][k], b[k][j]))
                ans[i][j] = add(ans[i][j], mul(b[i][k], a[k][j]), -1)
    return ans


def matrix_add(a, b, scale=Q(1)):
    return [[add(x, y, scale) for x, y in zip(ar, br)]
            for ar, br in zip(a, b)]


def is_zero(a):
    return all(not x for row in a for x in row)


def first_order_term(t1, t2):
    return [[add(derivative(t2[i][k], 0), derivative(t1[i][k], 1), -1)
             for k in range(len(t1))] for i in range(len(t1))]


def higgs_matrices(n, j):
    q1 = {(0,): Q(1), (n,): Q(1)}
    q2 = {(1,): Q(1), (n - 1,): Q(2)}
    kappa = Q(n, 4 * (n - 2))
    p1 = {(0,): Q(-1, 2), (n,): Q(1, 2)}
    p2 = {(1,): kappa, (n - 1,): -2 * kappa}
    low = [{(i,): Q(1)} for i in range(j + 1)]
    pivots = {}

    def independent(v):
        v = v.copy()
        for k in sorted(pivots):
            if v[k]:
                c = v[k]
                v = [x - c * y for x, y in zip(v, pivots[k])]
        inds = [k for k, x in enumerate(v) if x]
        if not inds:
            return False
        k = inds[0]
        c = v[k]
        pivots[k] = [x / c for x in v]
        return True

    for q in (q1, q2):
        for b in low:
            assert independent(vector(mul(q, b), n + j))
    high = []
    for i in range(n + j + 1):
        b = {(i,): Q(1)}
        if independent(vector(b, n + j)):
            high.append(b)
    assert len(high) == n - j - 1
    basis = low + high
    grades = [0] * len(low) + [1] * len(high)
    transforms = {}
    for source_grade in set(grades):
        columns, labels = [], []
        for target, (b, target_grade) in enumerate(zip(basis, grades)):
            ell = 1 + source_grade - target_grade
            if ell < 0:
                continue
            for y in range(ell + 1):
                x = ell - y
                columns.append(vector(mul(b, mul(power(q1, x), power(q2, y))),
                                      j + n * (source_grade + 1)))
                labels.append((target, (x, y)))
        transforms[source_grade] = (invert_columns(columns), labels)
    matrices = []
    for p in (p1, p2):
        t = empty_matrix(n)
        for source, (b, grade) in enumerate(zip(basis, grades)):
            inv, labels = transforms[grade]
            coeffs = matvec(inv, vector(mul(p, b), j + n * (grade + 1)))
            for c, (target, monomial) in zip(coeffs, labels):
                if c:
                    t[target][source][monomial] = c
            # Verify the reconstructed expression as a homogeneous u,v polynomial.
            reconstructed = {}
            for target in range(n):
                for (x, y), c in t[target][source].items():
                    reconstructed = add(reconstructed,
                                        mul(basis[target], mul(power(q1, x), power(q2, y))), c)
            assert reconstructed == mul(p, b)
        matrices.append(t)
    assert is_zero(commutator(*matrices))
    return matrices, grades, basis


def solve_linear(equations, rhs, unknowns):
    """Return exact rank, augmented rank, and a solution with free entries zero."""
    pivots = {}
    inconsistent = False
    for eq, target in zip(equations, rhs):
        row = list(eq) + [target]
        for k in sorted(pivots):
            if row[k]:
                c = row[k]
                row = [x - c * y for x, y in zip(row, pivots[k])]
        inds = [k for k in range(unknowns) if row[k]]
        if not inds:
            inconsistent = inconsistent or bool(row[-1])
            continue
        k = inds[0]
        c = row[k]
        pivots[k] = [x / c for x in row]
    rank = len(pivots)
    if inconsistent:
        return rank, rank + 1, None
    solution = [Q(0)] * unknowns
    for k in sorted(pivots, reverse=True):
        row = pivots[k]
        solution[k] = row[-1] - sum(row[t] * solution[t] for t in range(k + 1, unknowns))
    assert all(sum(x * y for x, y in zip(row, solution)) == b
               for row, b in zip(equations, rhs))
    return rank, rank, solution


def quantize(n, j):
    (t1, t2), grades, basis = higgs_matrices(n, j)
    dtheta = first_order_term(t1, t2)
    variations, unknown_labels = [], []
    for component in (0, 1):
        for target in range(j + 1):
            for source in range(j + 1, n):
                unit = empty_matrix(n)
                unit[target][source] = {(0, 0): Q(1)}
                variations.append(commutator(unit, t2) if component == 0 else commutator(t1, unit))
                unknown_labels.append((component, target, source))
    equations, rhs = [], []
    equation_labels = []
    for i in range(n):
        for k in range(n):
            monomials = set(dtheta[i][k])
            for v in variations:
                monomials.update(v[i][k])
            for monomial in sorted(monomials):
                equations.append([v[i][k].get(monomial, Q(0)) for v in variations])
                rhs.append(-dtheta[i][k].get(monomial, Q(0)))
                equation_labels.append((i, k, monomial))
    rank, aug_rank, solution = solve_linear(equations, rhs, len(variations))
    a = [empty_matrix(n), empty_matrix(n)]
    if solution is not None:
        for (component, target, source), val in zip(unknown_labels, solution):
            if val:
                a[component][target][source] = {(0, 0): val}
        curvature1 = matrix_add(matrix_add(dtheta, commutator(a[0], t2)),
                                commutator(t1, a[1]))
        curvature2 = matrix_add(first_order_term(*a), commutator(*a))
        assert is_zero(curvature1) and is_zero(curvature2)
    defect = (Q(j) - Q(n - 2, 2)) ** 2 / (2 * n) + Q(n - 4, 24)
    summary = dict(n=n, j=j, d=str(defect), unknowns=len(variations),
                   equations=len(equations), rank=rank, augmented_rank=aug_rank,
                   quantizes=solution is not None)
    detail = dict(summary=summary, basis=[dict(grade=g, v_exponent=next(iter(b))[0])
                                         for g, b in zip(grades, basis)],
                  theta1=t1, theta2=t2, A1=a[0], A2=a[1],
                  labels=unknown_labels, equations=equations, rhs=rhs,
                  equation_labels=equation_labels)
    return summary, detail


def format_matrix(a):
    return [[" + ".join(f"({c})*x^{i}*y^{j}" for (i, j), c in sorted(p.items())) or "0"
             for p in row] for row in a]


def obstruction_certificate(detail):
    """A directly checkable row relation C with C*linear_map=0, C*rhs!=0."""
    assert not detail["summary"]["quantizes"]
    c, b = detail["equations"], detail["rhs"]
    equations = [list(col) for col in zip(*c)] + [b]
    rhs = [Q(0)] * detail["summary"]["unknowns"] + [Q(1)]
    _, _, weights = solve_linear(equations, rhs, len(c))
    assert weights is not None
    denominator = lcm(*(v.denominator for v in weights))
    integers = [int(v * denominator) for v in weights]
    common = abs(reduce(gcd, integers))
    integers = [v // common for v in integers]
    for column in zip(*c):
        assert sum(a * x for a, x in zip(integers, column)) == 0
    residual = sum(a * x for a, x in zip(integers, b))
    assert residual
    return dict(terms=[dict(row=i, column=k, monomial=monomial, weight=w)
                       for (i, k, monomial), w in zip(detail["equation_labels"], integers) if w],
                residual=str(residual))


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--max-n", type=int, default=7)
    parser.add_argument("--detail")
    args = parser.parse_args()
    if args.detail:
        n, j = map(int, args.detail.split(","))
        summary, detail = quantize(n, j)
        output = {"summary": summary, "basis": detail["basis"]}
        output.update({key: format_matrix(detail[key]) for key in ("theta1", "theta2", "A1", "A2")})
        if not summary["quantizes"]:
            output["obstruction_certificate"] = obstruction_certificate(detail)
        print(json.dumps(output, indent=2))
    else:
        for n in range(3, args.max_n + 1):
            for j in range(n):
                summary, _ = quantize(n, j)
                print(json.dumps(summary), flush=True)
