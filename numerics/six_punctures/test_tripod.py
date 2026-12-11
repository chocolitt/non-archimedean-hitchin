import math
import random
import unittest

import tripod


class TripodTests(unittest.TestCase):
    def test_exact_tree_and_compact_representation(self):
        for prime in (2, 3, 5):
            matrices = tripod.representation((3, 2, 1), prime)
            certificate = tripod.tree_certificate(matrices, (3, 2, 1), prime)
            self.assertEqual(certificate["leaf_distances"], {"0,1": 5, "0,2": 4, "1,2": 3})
            self.assertEqual(certificate["peripheral_lengths"], [0]*6)
            generators = (matrices[0] @ matrices[2], matrices[0] @ matrices[4])
            self.assertTrue(all(g.det() == 1 for g in generators))
            for word in ([], [0, 0], [1, 1], [2, 2], [0, 0, 1, 1, 2, 2],
                         [0, 1, 1, 0], [1, 2, 2, 1]):
                self.assertEqual(tripod.compact_word_holonomy(word, generators), tripod.IDENTITY)
            # The compact group maps onto the free group on these generators.
            self.assertEqual(tripod.compact_word_holonomy([0, 1], generators), generators[0])
            self.assertEqual(tripod.compact_word_holonomy([0, 2], generators), generators[1])

    def test_compact_word_reduction_and_multiplication(self):
        matrices = tripod.representation((2, 3, 4))
        generators = (matrices[0] @ matrices[2], matrices[0] @ matrices[4])
        rng = random.Random(49)
        for _ in range(40):
            a, b = [[rng.randrange(3) for _ in range(2*rng.randrange(5))] for _ in range(2)]
            hol = lambda w: tripod.compact_word_holonomy(w, generators)
            self.assertEqual(hol(a+b), hol(a) @ hol(b))
            word = a+b
            reduced = []
            for letter in word:
                if reduced and reduced[-1] == letter:
                    reduced.pop()
                else:
                    reduced.append(letter)
            self.assertEqual(hol(word), hol(reduced))

    def test_symmetric_and_homogeneous_solution(self):
        a = tripod.compute((1, 1, 1))
        b = tripod.compute((2, 2, 2))
        self.assertEqual(a["zeros"], [[0., 1.], [0., -1.]])
        self.assertAlmostEqual(a["coefficients"]["a"], -.8727036852260126, places=12)
        for key in ("a", "b", "c"):
            self.assertAlmostEqual(b["coefficients"][key], 4*a["coefficients"][key], places=11)
        self.assertTrue(all(a["saddle_connection_checks"]))

    def test_asymmetric_shape_and_independent_trajectory_refinement(self):
        result = tripod.compute((5, 4, 3))
        u, v = result["zeros"][0]
        self.assertAlmostEqual(u, .31047365096847, places=10)
        self.assertAlmostEqual(v, 1.13495584239067, places=10)
        self.assertLess(result["quadrature_refinement_error"], 1e-9)
        self.assertLess(result["auxiliary_genus_three_period_check"]["maximum_distance_from_2Z"], 1e-9)
        self.assertTrue(all(reached for _, reached in
                            tripod.critical_trajectories(result["parameters"], step=.002)))
        self.assertEqual(result["compact_genus_two"]["simple_zeros_on_X"], 4)
        self.assertEqual(result["compact_genus_two"]["spectral_genus"], 5)

    def test_two_independent_shape_directions(self):
        a = tripod.compute((5, 4, 4))["zeros"][0]
        b = tripod.compute((4, 5, 4))["zeros"][0]
        determinant = a[0]*(b[1]-1) - b[0]*(a[1]-1)
        self.assertGreater(abs(determinant), .01)

    def test_invalid_inputs(self):
        for depths in ((0, 1, 1), (1.5, 1, 1), (1, 1)):
            with self.assertRaises(ValueError):
                tripod.representation(depths)
        with self.assertRaises(ValueError):
            tripod.solve_widths((1, -1, 1))
        with self.assertRaises(ValueError):
            tripod.compact_word_holonomy([0], (tripod.IDENTITY, tripod.IDENTITY))


if __name__ == "__main__":
    unittest.main()
