import unittest

import calc


class CalcTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(calc.add(2, 3), 5)

    def test_divide(self):
        self.assertEqual(calc.divide(10, 2), 5)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaisesRegex(ValueError, "cannot divide by zero"):
            calc.divide(1, 0)
        with self.assertRaises(ValueError):
            calc.divide(1.5, 0.0)

    def test_multiply(self):
        self.assertEqual(calc.multiply(3, 4), 12)
        self.assertEqual(calc.multiply(-2, 5), -10)
        self.assertEqual(calc.multiply(7, 0), 0)

    def test_raise_to(self):
        self.assertEqual(calc.raise_to(2, 3), 8)
        self.assertEqual(calc.raise_to(-2, 3), -8)
        self.assertEqual(calc.raise_to(5, 0), 1)
        self.assertEqual(calc.raise_to(2, -1), 0.5)
