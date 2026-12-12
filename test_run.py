import unittest

import numpy as np
from strategy import START, drawdown, simulate, weights


class Checks(unittest.TestCase):
    def test_lag(self):
        r = np.zeros(80)
        r[START - 1] = -0.2
        self.assertEqual(weights(r)[0], 1)
        self.assertLess(weights(r)[1], 0.2)
        self.assertTrue(all(0 <= w <= 1 for w in weights(r)))

    def test_cash_cost_and_peak(self):
        np.testing.assert_allclose(simulate([0.1, 0.1], [0, 1]), [0, 0.0995])
        np.testing.assert_allclose(drawdown([-0.1, 0.2]), [0, -0.1, 0])

    def test_drift_cost(self):
        # A gain moves a 50% allocation to 55/105 before rebalancing.
        net = simulate([0.1, 0], [0.5, 0.5], fee=0.001)
        self.assertAlmostEqual(net[1], -abs(0.5 - 55 / 105) * 0.001)
