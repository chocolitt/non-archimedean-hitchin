"""SageMath 10.7. Run with sage -python picard_seven_rank_four_char_two.py."""
from itertools import combinations

from sage.all import GF, PolynomialRing, diagonal_matrix, identity_matrix, matrix

field = GF(8, "u", modulus=[1, 1, 0, 1])
u = field.gen()
pairs = list(combinations(range(4), 2))


def second_coefficient(square):
    return sum(square[i, i] * square[j, j] + square[i, j] * square[j, i]
               for i, j in pairs)


def check_chart(exponents, case, chart):
    uniform = chart == "uniform"
    two_pairs = chart == "two pairs"
    names = ["a", "b", "c", "d"] + (["x"] if uniform else [])
    ring = PolynomialRing(field, names, order="degrevlex")
    a, b, c, d = ring.gens()[:4]
    x = ring.gen(4) if uniform else ring.one()
    space = (matrix(ring, [[1, 0], [0, 1], [1, 0], [0, 1]]) if two_pairs
             else matrix(ring, [[1, 0], [0, 1], [1, 1], [1, x]]))
    quotient = matrix(ring, [[space[2, 0], space[2, 1], 1, 0],
                             [space[3, 0], space[3, 1], 0, 1]])
    coefficients = matrix(ring, [[a, b], [c, d]])
    roots = [u**power for power in exponents]
    A = diagonal_matrix(ring, roots)
    A_inverse = diagonal_matrix(ring, [1 / root for root in roots])
    B = identity_matrix(ring, 4) + space * coefficients * quotient
    C, D, C_inverse = A * B, B * A, B * A_inverse
    W1, W2 = A * D**2, C_inverse**2 * D**2
    trace, middle = (1, 0) if case == 1 else (0, 1)
    equations = [C.trace() + trace, C_inverse.trace() + trace,
                 second_coefficient(C) + middle]
    nonzero = coefficients.det()
    if uniform:
        nonzero *= x * (x + 1)
    if two_pairs:
        equations.append(b + 1)
        nonzero *= c
    divisor = ring.ideal(nonzero)
    generators = ring.ideal(equations)
    for equation in (W1.trace(), second_coefficient(W1),
                     W2.trace(), second_coefficient(W2)):
        generators += ring.ideal(equation)
        generators = generators.saturation(divisor)[0]
        if generators.is_one():
            return
    raise AssertionError((exponents, case, chart, generators.groebner_basis()))


if __name__ == "__main__":
    counts = {"uniform": 0, "repeated pair": 0, "two pairs": 0}
    for exponents in ([0, 1, 2, 4], [2, 3, 4, 5]):
        for case in (1, 2):
            check_chart(exponents, case, "uniform")
            counts["uniform"] += 1
            for pair in pairs:
                rest = [i for i in range(4) if i not in pair]
                order = rest + list(pair)
                check_chart([exponents[i] for i in order], case, "repeated pair")
                counts["repeated pair"] += 1
                if pair[0] == 0:
                    order = [pair[0], rest[0], pair[1], rest[1]]
                    check_chart([exponents[i] for i in order], case, "two pairs")
                    counts["two pairs"] += 1
    print("Unit ideals on all charts:", counts)
