import unittest
import gini as m

class T(unittest.TestCase):
    def test_even(self):
        self.assertAlmostEqual(m.gini([1, 1]), 0.5)

    def test_pure(self):
        self.assertAlmostEqual(m.gini([5, 0]), 0.0)

    def test_bad(self):
        with self.assertRaises(ValueError):
            m.gini([0, 0])


    def test_gain(self):
        self.assertAlmostEqual(m.info_gain([2, 2], [[2, 0], [0, 2]]), 0.5)

if __name__ == "__main__":
    unittest.main()
