"""Tests for the expression calculator."""

import unittest

from Backend.Calculator import calculate, find_operators


class CalculatorTests(unittest.TestCase):
    def test_basic_arithmetic_and_precedence(self):
        self.assertEqual(calculate("2 + 3 * 4"), 14)
        self.assertEqual(calculate("(2 + 3) * 4"), 20)
        self.assertEqual(calculate("2 ** 3 ** 2"), 512)
        self.assertEqual(calculate("17 // 5"), 3)
        self.assertEqual(calculate("17 % 5"), 2)

    def test_trigonometric_functions_use_degrees(self):
        self.assertEqual(calculate("sin(0)"), 0)
        self.assertEqual(calculate("cos(0)"), 1)
        self.assertEqual(calculate("tan(0)"), 0)
        self.assertAlmostEqual(calculate("asin(1)"), 90)
        self.assertAlmostEqual(calculate("acos(1)"), 0)
        self.assertAlmostEqual(calculate("atan(1)"), 45)
        self.assertAlmostEqual(calculate("46 + 9 * 8 + sqrt(86 * sin(2))"), 119.732, places=3)

    def test_roots(self):
        self.assertEqual(calculate("sqrt(81)"), 9)
        self.assertAlmostEqual(calculate("cbrt(-27)"), -3)
        self.assertAlmostEqual(calculate("root(32, 5)"), 2)
        self.assertAlmostEqual(calculate("root(-8, 3)"), -2)

    def test_factorials(self):
        self.assertEqual(calculate("5!"), 120)
        self.assertEqual(calculate("factorial(6)"), 720)
        self.assertEqual(calculate("3! + 2"), 8)

    def test_lambda_expression(self):
        self.assertEqual(calculate("(lambda x: x + 1)(2)"), 3)

    def test_find_operators_reports_indexes_and_priorities(self):
        self.assertEqual(
            find_operators("2**3 + 4%3"),
            [
                {"index": 1, "value": "**", "priority": 3},
                {"index": 5, "value": "+", "priority": 1},
                {"index": 8, "value": "%", "priority": 2},
            ],
        )

    def test_invalid_expressions_raise_clear_errors(self):
        invalid_expressions = (
            "",
            "2 + unknown",
            "1 / 0",
            "sqrt(-1)",
            "(-1)!",
            "2.5!",
            "root(8, 0)",
            "root(-8, 2)",
            "sin()",
        )
        for expression in invalid_expressions:
            with self.subTest(expression=expression), self.assertRaises(
                (ValueError, ZeroDivisionError)
            ):
                calculate(expression)


if __name__ == "__main__":
    unittest.main()
