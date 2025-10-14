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

import pytest

def test_child_gets_0_percent():
    assert calculate_discount(10) == 0.0

def test_age_60_gets_10_percent():
    assert calculate_discount(60) == 0.10

def test_age_100_gets_no_fees():
    assert calculate_discount(100) == "No fees"

def test_negative_age_is_invalid():
    with pytest.raises(Exception):
        calculate_discount(-3)

def test_age_50_gets_10_percent():
    assert calculate_discount(50) == 0.10

def test_age_65_gets_15_percent():
    assert calculate_discount(65) == 0.15

def test_age_90_gets_no_fees():
    assert calculate_discount(90) == "No fees"

def test_age_over_120_is_invalid():
    with pytest.raises(Exception):
        calculate_discount(121)