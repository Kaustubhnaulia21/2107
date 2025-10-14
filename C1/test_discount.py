'''
The method you are testing is:
    calculate_discount(age)

The data type of each parameter is:
- age: integer

You can assume that the calculate_discount method is already imported into this python module,
so you can call "calculate_discount" directly.

Author: Kaustubh Singh naulia
Student ID: 35667907
'''
import pytest

def test_child_gets_0_percent():
    assert calculate_discount(10) == 0.0

def test_age_60_gets_10_percent():
    assert calculate_discount(60) == 0.10

def test_age_72_gets_15_percent():
    assert calculate_discount(72) == 0.15

def test_age_100_gets_no_fees():
    assert calculate_discount(100) == "No fees"