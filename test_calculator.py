import unittest

from calculator import add, subtract, multiply, divide


class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(5, 3), 8)

    # Implement remaining tests here
    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)

    def test_multiply(self):
        self.assertEqual(multiply(5, 3), 15)

    def test_divide(self):
        self.assertEqual(divide(6, 3), 2)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(5, 0)

    def test_add_negative_numbers(self):
        self.assertEqual(add(-5, -3), -8)

    def test_subtract_negative_numbers(self):
        self.assertEqual(subtract(-5, -3), -2)

    def test_multiply_negative_numbers(self):
        self.assertEqual(multiply(-5, -3), 15)

    def test_divide_negative_numbers(self):
        self.assertEqual(divide(-6, -3), 2)

    def test_add_floats(self):
        self.assertAlmostEqual(add(5.5, 3.2), 8.7)

    def test_subtract_floats(self):
        self.assertAlmostEqual(subtract(5.5, 3.2), 2.3)

    def test_multiply_floats(self):
        self.assertAlmostEqual(multiply(5.5, 3.2), 17.6)

    def test_divide_floats(self):
        self.assertAlmostEqual(divide(6.6, 3.3), 2.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(5, 0)

    def test_multiply_by_zero(self):
        self.assertEqual(multiply(5, 0), 0)


if __name__ == "__main__":
    unittest.main()