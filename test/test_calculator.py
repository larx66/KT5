import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from calculator import (
    calculate_simple_interest,
    calculate_compound_interest,
    calculate_tax
)

class TestCalculator(unittest.TestCase):
    # -------- simple interest --------

    def test_simple_interest_basic(self):
        self.assertEqual(calculate_simple_interest(1000, 10, 2), 200)
        self.assertEqual(calculate_simple_interest(500, 5, 1), 25)

    def test_simple_interest_zero(self):
        self.assertEqual(calculate_simple_interest(0, 10, 2), 0)

    def test_simple_interest_negative(self):
        with self.assertRaises(ValueError):
            calculate_simple_interest(-100, 10, 2)

    # -------- compound interest --------

    def test_compound_interest_basic(self):
        result = calculate_compound_interest(1000, 10, 2)
        self.assertEqual(round(result, 2), 1210.0)

        result2 = calculate_compound_interest(1000, 10, 2, 2)
        self.assertEqual(round(result2, 2), 1215.51)

    def test_compound_interest_zero(self):
        self.assertEqual(calculate_compound_interest(0, 10, 2), 0)

    def test_compound_interest_invalid(self):
        with self.assertRaises(ValueError):
            calculate_compound_interest(1000, 10, 2, 0)

        with self.assertRaises(ValueError):
            calculate_compound_interest(-100, 10, 2)

    # -------- tax --------

    def test_tax_basic(self):
        self.assertEqual(calculate_tax(1000, 10), 100)
        self.assertEqual(calculate_tax(500, 20), 100)

    def test_tax_zero(self):
        self.assertEqual(calculate_tax(1000, 0), 0)

    def test_tax_invalid(self):
        with self.assertRaises(ValueError):
            calculate_tax(1000, -5)

        with self.assertRaises(ValueError):
            calculate_tax(1000, 150)