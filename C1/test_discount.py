"""
The method you are testing is:
    calculate_discount(age)

The data type of each parameter is:
- age: integer

You can assume that the calculate_discount method is already imported into this python module,
so you can call "calculate_discount" directly.

Author: Kaustubh Singh Naulia
Student ID: 35667907
"""

import unittest
import pytest  # only used for the invalid input checks with raises if you prefer

class TestCalculateDiscount(unittest.TestCase):
    # -----------------------------
    # Boundary Value Analysis
    # -----------------------------
    def test_T1_boundary_age_49yrs(self):
        age = 49
        expected_discount = 0
        actual_result = calculate_discount(age)
        self.assertEqual(
            actual_result, expected_discount,
            f"test_T1_boundary_age_49yrs failed: Expected: {expected_discount} does not match {actual_result}"
        )

    def test_T2_boundary_age_50yrs(self):
        age = 50
        expected_discount = 10
        actual_result = calculate_discount(age)
        self.assertEqual(
            actual_result, expected_discount,
            f"test_T2_boundary_age_50yrs failed: Expected: {expected_discount} does not match {actual_result}"
        )

    def test_T3_boundary_age_51yrs(self):
        age = 51
        expected_discount = 10
        actual_result = calculate_discount(age)
        self.assertEqual(
            actual_result, expected_discount,
            f"test_T3_boundary_age_51yrs failed: Expected: {expected_discount} does not match {actual_result}"
        )

    def test_T4_boundary_age_64yrs(self):
        age = 64
        expected_discount = 10
        actual_result = calculate_discount(age)
        self.assertEqual(
            actual_result, expected_discount,
            f"test_T4_boundary_age_64yrs failed: Expected: {expected_discount} does not match {actual_result}"
        )

    def test_T5_boundary_age_65yrs(self):
        age = 65
        expected_discount = 15
        actual_result = calculate_discount(age)
        self.assertEqual(
            actual_result, expected_discount,
            f"test_T5_boundary_age_65yrs failed: Expected: {expected_discount} does not match {actual_result}"
        )

    def test_T6_boundary_age_66yrs(self):
        age = 66
        expected_discount = 15
        actual_result = calculate_discount(age)
        self.assertEqual(
            actual_result, expected_discount,
            f"test_T6_boundary_age_66yrs failed: Expected: {expected_discount} does not match {actual_result}"
        )

    def test_T7_boundary_age_89yrs(self):
        age = 89
        expected_discount = 15
        actual_result = calculate_discount(age)
        self.assertEqual(
            actual_result, expected_discount,
            f"test_T7_boundary_age_89yrs failed: Expected: {expected_discount} does not match {actual_result}"
        )

    def test_T8_boundary_age_90yrs(self):
        age = 90
        expected_discount = 100  # using 100 like your screenshot for No fees
        actual_result = calculate_discount(age)
        self.assertEqual(
            actual_result, expected_discount,
            f"test_T8_boundary_age_90yrs failed: Expected: {expected_discount} does not match {actual_result}"
        )

    def test_T9_boundary_age_91yrs(self):
        age = 91
        expected_discount = 100
        actual_result = calculate_discount(age)
        self.assertEqual(
            actual_result, expected_discount,
            f"test_T9_boundary_age_91yrs failed: Expected: {expected_discount} does not match {actual_result}"
        )

    # Invalids at the edges if your function raises on out of range
    def test_T10_invalid_negative_age(self):
        with self.assertRaises(Exception, msg="Negative age should raise an exception"):
            calculate_discount(-3)

    def test_T11_invalid_over_120(self):
        with self.assertRaises(Exception, msg="Age over 120 should raise an exception"):
            calculate_discount(121)

    # -----------------------------
    # Equivalence Partitioning
    # -----------------------------
    def test_age_40yrs(self):
        age = 40
        expected_discount = 0
        actual_discount = calculate_discount(age)
        self.assertEqual(
            actual_discount, expected_discount,
            f"FTest: test_age_40yrs failed. The expected discount is {expected_discount}, but got {actual_discount}"
        )

    def test_age_55yrs(self):
        age = 55
        expected_discount = 10
        actual_discount = calculate_discount(age)
        self.assertEqual(
            actual_discount, expected_discount,
            f"FTest: test_age_55yrs failed. The expected discount is {expected_discount}, but got {actual_discount}"
        )

    def test_age_70yrs(self):
        age = 70
        expected_discount = 15
        actual_discount = calculate_discount(age)
        self.assertEqual(
            actual_discount, expected_discount,
            f"FTest: test_age_70yrs failed. The expected discount is {expected_discount}, but got {actual_discount}"
        )

    def test_age_90yrs(self):
        age = 90
        expected_discount = 100  # No fees bucket
        actual_discount = calculate_discount(age)
        self.assertEqual(
            actual_discount, expected_discount,
            f"FTest: test_age_90yrs failed. The expected discount is {expected_discount}, but got {actual_discount}"
        )


if __name__ == "__main__":
    unittest.main()