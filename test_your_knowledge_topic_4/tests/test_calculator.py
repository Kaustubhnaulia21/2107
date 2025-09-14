# Student name:
# Student ID:

import math
import unittest
from src.calculator import Calculator

class TestCalculator(unittest.TestCase):
    def test_initial_answer_is_zero(self):
        c = Calculator()
        self.assertEqual(c.get_answer(), 0)

    def test_add_updates_answer_and_returns_self(self):
        c = Calculator()
        returned = c.add(4)
        self.assertIs(returned, c)
        self.assertEqual(c.get_answer(), 4)

    def test_subtract_and_multiply_chain(self):
        c = Calculator()
        c.add(10).subtract(3).multiply(2)
        self.assertEqual(c.get_answer(), 14)

    def test_power_raises_to_exponent(self):
        c = Calculator()
        c.add(3).power(3)
        self.assertEqual(c.get_answer(), 27)

    def test_reset_sets_answer_back_to_zero(self):
        c = Calculator()
        c.add(5).multiply(5)
        c.reset()
        self.assertEqual(c.get_answer(), 0)

    def test_operations_accept_int_and_float(self):
        for value in [5, 2.5]:
            with self.subTest(value=value):
                c = Calculator()
                c.add(value).multiply(2).subtract(1)
                self.assertTrue(math.isclose(c.get_answer(), (value * 2) - 1))