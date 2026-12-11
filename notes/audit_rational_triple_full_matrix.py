"""Independent full-matrix check of the rational-triple jet certificates.

Audit 2026-09-04. Reuses only polynomial arithmetic from the original script;
constructs all unknown coefficient/multiplier columns and computes the kernel
of the full system directly. No quotient-representative reduction is used.
"""
from fractions import Fraction
from itertools import combinations
import rational_triple_two_form_jet_check as old

F = Fraction
pairs = list(combinations(range(4), 2))
triples = list(combinations(range(4), 3))

def sign(seq):
    return (-1) ** sum(seq[i] > seq[j] for i in range(len(seq))
                     for j in range(i + 1, len(seq)))

def kernel(columns):
    """Ordinary exact RREF of the entire matrix, then a nullspace basis."""
    keys = sorted(set().union(*(c.keys() for c in columns)), key=str)
    rows = [[c.get(k, F(0)) for c in columns] for k in keys]
    pivots = []
    nrows, ncols = len(rows), len(columns)
    for col in range(ncols):
        row = len(pivots)
        pivot = next((i for i in range(row, nrows) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[row], rows[pivot] = rows[pivot], rows[row]
        pivot_value = rows[row][col]
        rows[row] = [v / pivot_value for v in rows[row]]
        for i in range(nrows):
            if i == row or not rows[i][col]:
                continue
            coefficient = rows[i][col]
            rows[i] = [a - coefficient * b for a, b in zip(rows[i], rows[row])]
        pivots.append(col)
        if len(pivots) == nrows:
            break
    for free in set(range(ncols)) - set(pivots):
        vector = [F(0)] * ncols
        vector[free] = F(1)
        for row, pivot in enumerate(pivots):
            vector[pivot] = -rows[row][free]
        yield vector

def full_matrix(I, D):
    N = D + 2
    columns, descriptors = [], []
    df = [[old.deriv(f, i) for i in range(4)] for f in I[:2]]
    for pair in pairs:
        i, j = pair
        k, l = [v for v in range(4) if v not in pair]
        wedge_image = old.add(old.mul(df[0][k], df[1][l]),
                             old.mul(df[0][l], df[1][k]), -1)
        wedge_sign = sign([i, j, k, l])
        for degree in range(D + 1):
            for monomial in old.monomials((1, 1, 1, 1), degree):
                column = {('wedge', exponent): coefficient * wedge_sign
                          for exponent, coefficient in
                          old.trunc(old.shift(wedge_image, monomial), N).items()}
                for variable in range(4):
                    if variable in pair or not monomial[variable]:
                        continue
                    exponent = list(monomial)
                    exponent[variable] -= 1
                    triple = tuple(sorted((variable, i, j)))
                    column[('closed', triple, tuple(exponent))] = F(
                        sign((variable, i, j)) * monomial[variable])
                columns.append(column)
                descriptors.append(('form', pair, monomial))
    for equation, f in enumerate(I):
        order = min(map(sum, f))
        for degree in range(N - order + 1):
            for monomial in old.monomials((1, 1, 1, 1), degree):
                columns.append({('wedge', exponent): coefficient
                                for exponent, coefficient in
                                old.trunc(old.shift(f, monomial), N).items()})
                descriptors.append(('ideal', equation, monomial))
    return columns, descriptors

def pfaffian_polarization(a, b):
    return (a[0] * b[5] + a[5] * b[0] - a[1] * b[4] - a[4] * b[1]
            + a[2] * b[3] + a[3] * b[2])

def audit(name, I, D, expected=False, show_survivor=False):
    columns, descriptors = full_matrix(I, D)
    constants_at = [descriptors.index(('form', pair, old.zero)) for pair in pairs]
    full_vectors = list(kernel(columns))
    constant_vectors = [[v[i] for i in constants_at] for v in full_vectors]
    symplectic = any(pfaffian_polarization(a, b)
                     for a in constant_vectors for b in constant_vectors)
    # Compare entire permitted constant subspaces, not just the Pfaffian
    # verdict, with the repaired quotient implementation.
    _, quotient_constants = old.jet(name, I, D, quiet=True)
    def rank(vectors):
        if not vectors:
            return 0
        columns = [{i: c for i, c in enumerate(v) if c} for v in vectors]
        return len(columns) - sum(1 for _ in kernel(columns))
    actual_rank = rank(constant_vectors)
    assert actual_rank == rank(quotient_constants), (name, D, 'rank mismatch')
    assert actual_rank == rank(constant_vectors + quotient_constants), (
        name, D, 'different constant subspaces')
    print(name, 'D=', D, 'SYMP=', symplectic, flush=True)
    assert symplectic == expected, (name, D, symplectic, expected)
    if show_survivor:
        for index, a in enumerate(constant_vectors):
            if pfaffian_polarization(a, a):
                print('  survivor form coefficients:',
                      [(descriptor, str(c)) for descriptor, c in
                       zip(descriptors, full_vectors[index])
                       if c and descriptor[0] == 'form'], flush=True)
                # Independently verify each displayed full nullspace vector.
                total = {}
                for column, coefficient in zip(columns, full_vectors[index]):
                    for key, value in column.items():
                        total[key] = total.get(key, F(0)) + coefficient * value
                assert not any(total.values())
                break
    return symplectic

if __name__ == '__main__':
    x, y, z, w = old.x, old.y, old.z, old.w
    A, M, P = old.A, old.M, old.P
    for m in (3, 4):
        for n in (1, 2):
            f = A(P(y, 2), P(w, m - 1))
            audit(('C', m, n), [A(M(x,z),M(P(y,n+1),f),-1),
                  A(M(f,w),P(z,2),-1),A(M(x,w),M(P(y,n+1),z),-1)], 1)
    for k in (2, 3):
        for n in (1, 2):
            f = A(P(y,k),M(y,w))
            audit(('B_odd',n,k),[A(M(x,z),M(P(y,n+1),f),-1),
                  A(M(f,w),P(z,2),-1),A(M(x,w),M(P(y,n+1),z),-1)],1)
    for n in (0,1,2,3):
        f = A(P(y,3),P(w,3))
        audit(('F',n),[A(M(x,z),M(P(y,n+1),f),-1),
              A(M(f,w),P(z,2),-1),A(M(x,w),M(P(y,n+1),z),-1)],2)
    for n in (1,2):
        for k in (2,3):
            f=A(z,P(y,k))
            audit(('B_even',n,k),[A(M(x,f),M(P(y,n+2),w),-1),
                  A(M(y,P(w,2)),M(z,f),-1),A(M(x,w),M(P(y,n+1),z),-1)],1)
    for k in (2, 3):
        f = A(z, P(y,k))
        audit(('B_even',0,k), [A(M(x,f),M(P(y,2),w),-1),
              A(M(y,P(w,2)),M(z,f),-1),A(M(x,w),M(y,z),-1)], 1,
              expected=True, show_survivor=True)
    f=A(P(y,2),z)
    I0=[A(M(x,f),M(y,P(w,2)),-1),A(P(w,3),M(z,f),-1),A(M(x,w),M(y,z),-1)]
    audit(('D',0), I0, 1, expected=True, show_survivor=True)
    audit(('D',0), I0, 2)
    for n in (1,2,3):
        audit(('D',n),[A(M(x,f),M(P(y,n+1),P(w,2)),-1),
              A(P(w,3),M(z,f),-1),A(M(x,w),M(P(y,n+1),z),-1)],2)
    f=A(y,P(w,2))
    audit('E_6,0',[A(M(P(x,2),z),M(f,y),-1),A(M(y,w),P(z,2),-1),
                  A(M(P(x,2),w),M(f,z),-1)],1)
    f=A(P(x,2),P(w,3))
    audit('E_0,7',[A(M(f,z),P(y,2),-1),A(M(y,w),P(z,2),-1),
                  A(M(f,w),M(y,z),-1)],1)
    f=A(y,P(x,2))
    audit('E_7,0',[A(M(P(w,2),z),M(f,y),-1),A(M(y,w),P(z,2),-1),
                  A(P(w,3),M(f,z),-1)],1)
    for k in (2,3):
        f=A(M(x,w),P(x,k))
        audit(('H_3k-1',k),[A(M(f,z),P(y,2),-1),A(M(y,w),P(z,2),-1),A(M(f,w),M(y,z),-1)],1)
        f=A(y,P(x,k))
        audit(('H_3k',k),[A(M(M(x,w),z),M(f,y),-1),A(M(y,w),P(z,2),-1),A(M(x,P(w,2)),M(f,z),-1)],1)
        f=A(z,P(x,k))
        audit(('H_3k+1',k),[A(M(M(x,w),f),P(y,2),-1),A(M(y,w),M(f,z),-1),A(M(x,P(w,2)),M(y,z),-1)],1)
    Ic=[A(M(x,z),P(y,2),-1),A(M(y,w),P(z,2),-1),A(M(x,w),M(y,z),-1)]
    audit('cubic positive control', Ic, 1, expected=True, show_survivor=True)
