"""Run with sage -python torsion_quotient_of_the_tetrahedral_character_curve.py."""

from itertools import combinations, product

from sage.all import GF, QQ, NumberField, PolynomialRing, identity_matrix, matrix, vector


def tetrahedral_matrices(field, x, y, f):
    z = x * x / y
    g = (1 + z * f) / y
    p = matrix(field, [[1+x, 0, y, 0], [0, 1+x, f, y],
                       [z, 0, 1+x, 0], [g, z, 0, 1+x]])
    d = matrix(field, [[1, 0, 0, 0], [0, 0, 1, 0],
                       [0, 1, 1, 0], [0, 0, 1, 1]])
    return p, d


def extra_word(p, d):
    x, y = p*d, p.inverse()*d
    return x * (x*y)**2


def verify_matrices():
    polynomials = PolynomialRing(GF(2), "s")
    field = polynomials.fraction_field()
    s = field.gen()
    unit = identity_matrix(field, 4)
    for x, y, f in [(s+1, s, field.one()), (field.one(), s, s+1)]:
        p, d = tetrahedral_matrices(field, x, y, f)
        assert p**4 == d**3 == (p**2*d)**3 == (d*p.inverse())**5 == unit
        w = extra_word(p, d)
        assert w.charpoly().list() == [1, 0, 0, 0, 1]
        assert w**4 == unit and w**2 != unit
        assert (p*d).trace() == s + 1

    polynomials = PolynomialRing(QQ, "a")
    a = polynomials.gen()
    field = NumberField(a**4-a**2-1, "v")
    a = field.gen()
    h = a*a
    p = matrix(field, [[1, 0, 0], [0, a, -h], [0, h, -a]])
    d = matrix(field, [[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    unit = identity_matrix(field, 3)
    assert p**4 == d**3 == (p**2*d)**3 == (d*p.inverse())**5 == unit
    assert extra_word(p, d).charpoly().list() == [-1, -8*h-5, 8*h+5, 1]


def first_betti_numbers(permutations):
    """Use the lifted presentation two-complex on one transitive orbit."""
    degree = len(permutations[0])
    seen = {0}
    orbit = [0]
    for point in orbit:
        for permutation in permutations:
            image = permutation[point]
            if image not in seen:
                seen.add(image)
                orbit.append(image)
    assert len(orbit) == degree
    inverses = [[0]*degree for _ in permutations]
    for j, permutation in enumerate(permutations):
        assert sorted(permutation) == list(range(degree))
        for point, image in enumerate(permutation):
            inverses[j][image] = point

    x, y = [1, 2], [-1, 2]
    w = x + (x + y)*2
    relators = [([1], 4), ([2], 3), ([1, 1, 2], 3), ([2, -1], 5), (w, 4)]
    rows, answers = [], []
    for word, exponent in relators:
        images, boundaries = [], []
        for point in range(degree):
            current, edges = point, []
            for letter in reversed(word):
                j = abs(letter)-1
                if letter > 0:
                    edges.append((j*degree+current, 1))
                    current = permutations[j][current]
                else:
                    current = inverses[j][current]
                    edges.append((j*degree+current, -1))
            images.append(current)
            boundaries.append(edges)

        seen = set()
        for point in range(degree):
            if point in seen:
                continue
            current, length, row = point, 0, {}
            while current not in seen:
                length += 1
                seen.add(current)
                for edge, sign in boundaries[current]:
                    row[edge] = row.get(edge, 0) + sign
                current = images[current]
            assert current == point and exponent % length == 0
            rows.append(row)

        if len(rows) and (word == [2, -1] or word == w):
            entries = {(i, j): a for i, row in enumerate(rows)
                       for j, a in row.items() if a}
            boundary = matrix(QQ, len(rows), 2*degree, entries, sparse=True)
            answers.append(degree + 1 - boundary.rank())
    return tuple(answers)


def subset_actions():
    p, d = [2, 7, 5, 4, 3, 1, 6], [2, 4, 7, 1, 5, 3, 6]
    for k, expected in [(1, (0, 0)), (2, (1, 0)), (3, (1, 0))]:
        subsets = list(combinations(range(1, 8), k))
        indices = {s: i for i, s in enumerate(subsets)}
        perms = [[indices[tuple(sorted(g[i-1] for i in s))] for s in subsets]
                 for g in (p, d)]
        assert first_betti_numbers(perms) == expected
        print(f"{len(subsets)} subsets: {expected}")


def projective_actions():
    polynomials = PolynomialRing(GF(2), "u")
    u = polynomials.gen()
    field = GF(8, name="s", modulus=u**3+u+1)
    s = field.gen()
    points = [(field.zero(),)*i + (field.one(),) + tail for i in range(4)
              for tail in product(field, repeat=3-i)]
    indices = {point: i for i, point in enumerate(points)}

    def permutation(g):
        result = []
        for point in points:
            image = g * vector(field, point)
            scale = next(entry for entry in image if entry)
            result.append(indices[tuple(image / scale)])
        return result

    for x, y, f in [(s+1, s, field.one()), (field.one(), s, s+1)]:
        p, d = tetrahedral_matrices(field, x, y, f)
        for matrices in [(p, d), (p.inverse().transpose(), d.inverse().transpose())]:
            assert first_betti_numbers([permutation(g) for g in matrices]) == (1, 0)
    print("585 projective points and dual points, both branches: (1, 0)")


if __name__ == "__main__":
    verify_matrices()
    subset_actions()
    projective_actions()
