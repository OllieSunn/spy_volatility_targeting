import unittest
import numpy as np
from strategy import weights,simulate,drawdown,START

class Checks(unittest.TestCase):
    def test_lag(self):
        r = np.zeros(80)
        r[START-1] = -.2
        self.assertEqual(weights(r)[0], 1)
        self.assertLess(weights(r)[1], .2)
        self.assertTrue(all(0<=w<=1 for w in weights(r)))

    def test_cash_cost_and_peak(self):
        np.testing.assert_allclose(simulate([.1,.1],[0,1]),[0,.0995])
        np.testing.assert_allclose(drawdown([-.1,.2]),[0,-.1,0])
