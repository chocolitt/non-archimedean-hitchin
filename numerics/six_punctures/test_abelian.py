import unittest

import abelian


class AbelianTests(unittest.TestCase):
    def test_integral_real_periods_at_independent_resolution(self):
        for character in ((1, 0, 0, 0), (1, 1, 0, 0), (2, -3, 5, 1)):
            c0, c1 = abelian.one_form(character, panels=128)
            actual = [c0*x+c1*y for x, y in abelian.periods(panels=768)]
            self.assertLess(max(abs(z.real-2*n) for z, n in zip(actual, character)), 2e-11)

    def test_complex_image_point_and_homogeneity(self):
        first = abelian.compute((1, 1, 0, 0))
        second = abelian.compute((2, 2, 0, 0))
        self.assertGreater(abs(first["coefficients"]["a"][1]), .1)
        self.assertLess(first["spectral_discriminant_absolute_error"], 1e-14)
        for key in ("a", "b", "c"):
            for x, y in zip(first["coefficients"][key], second["coefficients"][key]):
                self.assertAlmostEqual(y, 4*x, places=12)

    def test_zero_character_and_invalid_input(self):
        self.assertEqual(abelian.compute((0, 0, 0, 0))["coefficients"],
                         {"a": [0., 0.], "b": [0., 0.], "c": [0., 0.]})
        for character in ((1, 2), (1., 0, 0, 0), (True, 0, 0, 0)):
            with self.assertRaises(ValueError):
                abelian.one_form(character)


if __name__ == "__main__":
    unittest.main()
