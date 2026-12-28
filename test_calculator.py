"""Unit tests for calculator.py."""

import unittest

from calculator import (
    add,
    divide,
    evaluate_expression,
    multiply,
    parse_number,
    run_cli,
    subtract,
)


class TestCalculator(unittest.TestCase):
    """Test suite for basic calculator operations and CLI."""

    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-5, 3), -2)
        self.assertEqual(add(-4, -6), -10)
        self.assertAlmostEqual(add(0.1, 0.2), 0.3, places=7)

    def test_subtract(self):
        self.assertEqual(subtract(10, 4), 6)
        self.assertEqual(subtract(4, 10), -6)
        self.assertEqual(subtract(-5, -3), -2)
        self.assertAlmostEqual(subtract(5.5, 2.2), 3.3, places=7)

    def test_multiply(self):
        self.assertEqual(multiply(3, 4), 12)
        self.assertEqual(multiply(-3, 4), -12)
        self.assertEqual(multiply(-3, -4), 12)
        self.assertEqual(multiply(99, 0), 0)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5.0)
        self.assertEqual(divide(7, 2), 3.5)
        self.assertEqual(divide(-9, 3), -3.0)
        self.assertEqual(divide(0, 5), 0.0)

    def test_divide_by_zero_raises(self):
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)
        with self.assertRaises(ZeroDivisionError):
            divide(-5, 0)

    def test_parse_number_rejects_nan_and_inf(self):
        self.assertEqual(parse_number(" 42.5 "), 42.5)
        for bad in ("abc", "nan", "inf", "-inf"):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    parse_number(bad)

    def test_evaluate_expression_rejects_bad_operator(self):
        with self.assertRaises(ValueError):
            evaluate_expression(2, "%", 3)

    def test_cli_loop_happy_path_and_quit(self):
        inputs = iter(["", "8 + 2", "10 / 4", "quit"])
        outputs = []

        run_cli(input_func=lambda _: next(inputs), output_func=outputs.append)

        self.assertIn("= 10.0", outputs)
        self.assertIn("= 2.5", outputs)
        self.assertIn("Goodbye.", outputs)

    def test_cli_loop_handles_errors_without_crashing(self):
        inputs = iter(["bad input", "5 / 0", "2 ^ 3", "q"])
        outputs = []

        run_cli(input_func=lambda _: next(inputs), output_func=outputs.append)

        self.assertTrue(any(msg.startswith("Format error:") for msg in outputs))
        self.assertTrue(any(msg.startswith("Math error:") for msg in outputs))
        self.assertTrue(any(msg.startswith("Input error:") for msg in outputs))
        self.assertIn("Goodbye.", outputs)

    def test_cli_loop_handles_eof(self):
        def raise_eof(_):
            raise EOFError

        outputs = []
        run_cli(input_func=raise_eof, output_func=outputs.append)
        self.assertIn("\nExiting calculator.", outputs)


if __name__ == "__main__":
    unittest.main()
