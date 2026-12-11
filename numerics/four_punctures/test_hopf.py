"""Run with: python3 -m unittest discover -s numerics/four_punctures -v."""

from decimal import Decimal, localcontext
from fractions import Fraction as Q
import math
import random
import unittest

import hopf


def complex_value(value):
    return complex(value["real"], value["imag"])


class HopfTests(unittest.TestCase):
    def assertClose(self, left, right, tolerance=2e-12):
        self.assertLess(abs(left - right), tolerance * max(1, abs(right)))

    def test_nonabelian_representation_and_certificate(self):
        for p in (2, 3, 5, 7):
            for width in (1, 2, 3):
                matrices = hopf.nonabelian_example(p, width)
                hopf.validate(matrices, p)
                self.assertTrue(all(m @ m @ m == hopf.IDENTITY for m in matrices))
                self.assertNotEqual(matrices[0] @ matrices[2], matrices[2] @ matrices[0])
                certificate = hopf.balanced_certificate(matrices, p)
                self.assertEqual(certificate["width"], width)
                result = hopf.finite_energy(matrices, p, 2)
                self.assertEqual(result["status"], "certified_cylinder")
                self.assertClose(complex_value(result["coefficient"]),
                                 -0.1454506142043355 * width ** 2)

    def test_independent_high_precision_symmetric_value(self):
        with localcontext() as context:
            context.prec = 65
            a, b = Decimal(1), (Decimal(1) / 2).sqrt()
            for _ in range(15):
                a, b = (a + b) / 2, (a * b).sqrt()
            pi = Decimal("3.1415926535897932384626433832795028841971693993751058209749445923")
            reference = -2 * a * a / (pi * pi)
            coefficient = hopf.period_coefficient(2, (1, 0), 1)[0]
            self.assertClose(coefficient, float(reference), 5e-16)

    def test_periods_against_independent_quadrature(self):
        for t in (1.1, 2, 5, 2 + .6j, .3 + 1j, -1 + .7j, 2 - .6j):
            for a, b in zip(hopf.periods(t), hopf.simpson_periods(t)):
                self.assertClose(a, b)

    def test_period_lattice_and_cylinder_width(self):
        for t in (1.2, 2, 4, 2 + .6j):
            coefficient, root, omega, target, error = hopf.period_coefficient(t, (2, 3), 2)
            self.assertLess(error, 1e-12)
            self.assertClose((root * (2 * omega[0] + 3 * omega[1])).real, 0)
            self.assertEqual(target, (-12, 8))
            # A transverse primitive cycle (-1,-1) has intersection 1 with (2,3).
            self.assertClose(abs((root * (-omega[0] - omega[1])).real), 4)
            self.assertClose(coefficient, root * root)
        # Direct integral across the real interval [1,t], distinct from the
        # complete-elliptic-integral period formula used by the solver.
        for t in (1.2, 2, 4):
            coefficient = hopf.period_coefficient(t, (1, 0), 3)[0]
            panels = 2048
            step = math.pi / (2 * panels)
            integral = 0
            for j in range(panels + 1):
                weight = 1 if j in (0, panels) else 4 if j % 2 else 2
                integral += weight * 2 / math.sqrt(1 + (t - 1) * math.sin(j * step) ** 2)
            width = math.sqrt(-coefficient.real) * integral * step / 3
            self.assertClose(width, 3)

    def test_hurwitz_inverses_braid_relation_and_character(self):
        matrices = hopf.nonabelian_example()
        for move in ("1", "2"):
            transformed = hopf.hurwitz(matrices, move)
            hopf.validate(transformed, 2)
            self.assertEqual(hopf.hurwitz(transformed, move + "-"), matrices)
        def apply(word):
            value = matrices
            for move in word:
                value = hopf.hurwitz(value, move)
            return value
        self.assertEqual(apply(("1", "2", "1")), apply(("2", "1", "2")))

    def test_search_against_independent_dihedral_periods(self):
        # Independent oracle: signed translations of AB and BC in an
        # apartment, rather than a core obtained from the braid search.
        rng = random.Random(304)
        w = hopf.Matrix(0, -1, 1, 0)
        for _ in range(24):
            k0, k1, kt = [rng.randint(-3, 3) for _ in range(3)]
            kinf = k0 - k1 + kt
            matrices = tuple(hopf.Matrix(Q(2) ** k, 0, 0, Q(2) ** -k) @ w
                             for k in (k0, k1, kt, kinf))
            if k0 == k1 == kt:
                self.assertEqual(hopf.finite_energy(matrices, 2, 2)["status"], "bounded")
                continue
            t = 2 + .6j
            result = hopf.finite_energy(matrices, 2, t)
            self.assertEqual(result["status"], "certified_cylinder")
            a, b = 2 * (k0 - k1), 2 * (k1 - kt)
            scale = math.gcd(abs(a), abs(b))
            core = (b // scale, -a // scale)
            reference = hopf.period_coefficient(t, core, scale / 2)[0]
            self.assertClose(complex_value(result["coefficient"]), reference)

    def test_conjugacy_invariance(self):
        matrices = hopf.nonabelian_example()
        g = hopf.Matrix(1, Q(5, 8), 0, 1)
        conjugated = tuple(g @ matrix @ g.inverse() for matrix in matrices)
        a = hopf.finite_energy(matrices, 2, 2)
        b = hopf.finite_energy(conjugated, 2, 2)
        self.assertEqual(a["coefficient"], b["coefficient"])
        self.assertEqual(a["certificate"]["width"], b["certificate"]["width"])

    def test_search_budget_is_not_a_nonexistence_claim(self):
        result = hopf.finite_energy(hopf.nonabelian_example(), 2, 2, max_nodes=0)
        self.assertEqual(result["status"], "search_exhausted")
        self.assertNotIn("coefficient", result)

    def test_logarithmic_hopf_from_finite_differences(self):
        matrices = hopf.diagonal_example()
        output = hopf.diagonal_logarithmic(matrices, 2, 2, [.2, -.3, .1])
        residues = [complex_value(x) for x in output["square_root_residues"]]
        points = (0, 1, 2)
        z = .4 + .7j
        import cmath
        def h(w):
            return sum((r * cmath.log(w - a)).real for r, a in zip(residues, points))
        exact = sum(r / (z - a) for r, a in zip(residues, points)) ** 2
        errors = []
        for step in (1e-2, 5e-3, 2.5e-3):
            dx = (h(z + step) - h(z - step)) / (2 * step)
            dy = (h(z + 1j * step) - h(z - 1j * step)) / (2 * step)
            errors.append(abs((dx - 1j * dy) ** 2 - exact))
        self.assertGreater(errors[0] / errors[1], 3.9)
        self.assertGreater(errors[1] / errors[2], 3.9)
        self.assertClose(sum(residues), 0)
        zero_drift = hopf.diagonal_logarithmic(matrices, 2, 2)
        for value in zero_drift["double_pole_coefficients"]:
            self.assertClose(complex_value(value), -1 / math.pi ** 2)
        self.assertEqual(hopf.finite_energy(matrices, 2, 2)["status"], "requires_end_data")

    def test_validation_and_bounded_case(self):
        self.assertEqual(hopf.finite_energy((hopf.IDENTITY,) * 4, 2, 2)["status"], "bounded")
        for p in (1, 4, 9):
            with self.assertRaises(ValueError):
                hopf.validate((hopf.IDENTITY,) * 4, p)
        with self.assertRaises(ValueError):
            hopf.validate((hopf.Matrix(2, 0, 0, 1),) + (hopf.IDENTITY,) * 3, 2)
        with self.assertRaises(ValueError):
            hopf.validate((hopf.NEGATIVE_IDENTITY,) + (hopf.IDENTITY,) * 3, 2)
        for t in (0, 1, .5, -1):
            with self.assertRaises(ValueError):
                hopf.periods(t)


if __name__ == "__main__":
    unittest.main()
