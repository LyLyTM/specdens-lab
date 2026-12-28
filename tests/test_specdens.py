import sys
import unittest
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from specdens_lab import (atomic_poles, atomic_variance, config_census,
                          cycle_closed_walks, dimer_ground, hubbard1_fermi,
                          hubbard1_poles, lorentzian_tilde, moments,
                          quasiparticle_weight, residue_from_slope,
                          support_gap, three_pole, two_pole_resolved,
                          window_weight)


class TestAtomic(unittest.TestCase):
    def test_half_filling_equal_weights(self):
        self.assertEqual(atomic_poles(0, 4, F(1, 2)),
                         [(F(0), F(1, 2)), (F(4), F(1, 2))])

    def test_sum_rules(self):
        for n in [F(0), F(1, 2), F(1), F(3, 2), F(2)]:
            m = moments(atomic_poles(0, 4, n / 2), 2)
            self.assertEqual(m[0], 1)
            self.assertEqual(m[1], 2 * n)  # eps + U*n/2

    def test_variance_max_at_half_filling(self):
        self.assertEqual(atomic_variance(4, 1), 4)
        self.assertEqual(atomic_variance(4, F(1, 2)), 3)
        self.assertEqual(atomic_variance(4, 0), 0)
        self.assertEqual(atomic_variance(4, 2), 0)


class TestThreePole(unittest.TestCase):
    def test_weight_conserved(self):
        for U in [0, 2, 4, 6, 8, 12]:
            self.assertEqual(moments(three_pole(U), 0)[0], 1)

    def test_residue_endpoints(self):
        self.assertEqual(quasiparticle_weight(0), 1)
        self.assertEqual(quasiparticle_weight(4), F(3, 4))
        self.assertEqual(quasiparticle_weight(8), 0)
        self.assertEqual(quasiparticle_weight(12), 0)

    def test_m2_and_gap(self):
        self.assertEqual(moments(three_pole(6), 2)[2], F(81, 16))
        self.assertEqual(support_gap(three_pole(6)), 0)
        self.assertEqual(support_gap(three_pole(8)), 4)
        self.assertEqual(support_gap(three_pole(12)), 6)

    def test_fermi_cliff(self):
        self.assertEqual(lorentzian_tilde(0, three_pole(6), F(1, 4)),
                         F(256, 145))
        self.assertEqual(lorentzian_tilde(0, three_pole(8), F(1, 4)),
                         F(4, 257))


class TestBroadening(unittest.TestCase):
    def test_resolution_threshold(self):
        # Analytic threshold U > 2*eta/sqrt(3) ~ 1.155*eta.
        self.assertFalse(two_pole_resolved(F(1, 4), F(1, 4)))      # U/eta=1
        self.assertTrue(two_pole_resolved(F(3, 8), F(1, 4)))       # U/eta=3/2

    def test_valley_peak_ratio(self):
        eta, U = F(1, 4), F(1, 2)
        poles = [(-U / 2, F(1, 2)), (U / 2, F(1, 2))]
        ratio = (lorentzian_tilde(0, poles, eta)
                 / lorentzian_tilde(U / 2, poles, eta))
        self.assertEqual(ratio, F(5, 6))

    def test_damping_window(self):
        self.assertAlmostEqual(window_weight(0, 1, 1.0), 0.5, places=12)
        self.assertAlmostEqual(window_weight(0, 1, 0.25), 0.8440, places=4)


class TestHubbardI(unittest.TestCase):
    def test_fermi_suppression(self):
        self.assertEqual(hubbard1_fermi(0, 0, F(1, 10)), 10)
        self.assertEqual(hubbard1_fermi(0, 2, F(1, 10)), F(10, 101))

    def test_k_dependence_erased(self):
        ratio0 = hubbard1_fermi(0, 0, F(1, 10)) / hubbard1_fermi(4, 0, F(1, 10))
        ratio8 = hubbard1_fermi(0, 8, F(1, 10)) / hubbard1_fermi(4, 8, F(1, 10))
        self.assertEqual(ratio0, 1601)
        self.assertLess(ratio8, F(1001, 1000))

    def test_pole_weights_sum_to_one(self):
        for eps, U in [(0, 2), (2, 4), (2, 8), (-3, 5)]:
            total = sum(w for _, w in hubbard1_poles(eps, U))
            self.assertAlmostEqual(total, 1.0, places=12)


class TestCensusAndBand(unittest.TestCase):
    def test_config_census(self):
        census = config_census(4)
        self.assertEqual(sum(census.values()), 256)
        half = {d: sum(c for (n, dd, sz), c in census.items()
                       if n == 4 and dd == d) for d in range(3)}
        self.assertEqual(half, {0: 16, 1: 48, 2: 6})
        mean_d = F(sum(d * c for d, c in half.items()), sum(half.values()))
        self.assertEqual(mean_d, F(6, 7))

    def test_band_moments(self):
        self.assertEqual([cycle_closed_walks(64, m) for m in (0, 2, 4, 6, 8)],
                         [1, 2, 6, 20, 70])  # central binomial coefficients
        self.assertEqual(cycle_closed_walks(4, 4), 8)  # finite-size wrap
        self.assertEqual(cycle_closed_walks(64, 3), 0)  # bipartite: odd = 0


class TestDimerAndResidue(unittest.TestCase):
    def test_dimer_limits(self):
        e0, d0 = dimer_ground(0)
        self.assertAlmostEqual(e0, -2.0, places=12)
        self.assertAlmostEqual(d0, 0.5, places=12)
        e16, d16 = dimer_ground(16)
        self.assertAlmostEqual(e16, -0.2462, places=4)
        self.assertAlmostEqual(d16, 0.0149, places=4)
        # Large-U superexchange asymptote E0 ~ -4t^2/U.
        self.assertAlmostEqual(dimer_ground(400)[0], -4 / 400, places=4)

    def test_residue(self):
        self.assertEqual(residue_from_slope(0), 1)
        self.assertEqual(residue_from_slope(-3), F(1, 4))
        self.assertEqual(residue_from_slope(-9), F(1, 10))


if __name__ == "__main__":
    unittest.main()
