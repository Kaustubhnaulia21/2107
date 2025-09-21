
import math
import pytest

from src.calculator import Calculator

def test_initial_answer_is_zero():
    c = Calculator()
    assert c.get_answer() == 0

def test_add_updates_answer_and_allows_chaining():
    c = Calculator()
    result = c.add(4)
    assert isinstance(result, Calculator)  # supports chaining
    assert c.get_answer() == 4

def test_subtract_updates_answer():
    c = Calculator().add(10)
    c.subtract(3)
    assert c.get_answer() == 7

def test_multiply_updates_answer():
    c = Calculator().add(5)
    c.multiply(2)
    assert c.get_answer() == 10

def test_power_updates_answer():
    c = Calculator().add(3)
    c.power(3)  # 3^3
    assert c.get_answer() == 27

def test_reset_sets_answer_to_zero_and_allows_chaining():
    c = Calculator().add(3).multiply(4)
    c.reset()
    assert c.get_answer() == 0
    # reset should return self to keep a fluent style too
    assert isinstance(c.reset(), Calculator)

def test_method_chaining_sequence():
    c = Calculator()
    c.add(1).multiply(4).subtract(1)
    assert c.get_answer() == 3

@pytest.mark.parametrize("bad", [None, "3", object(), [1], {2: 3}])
def test_raising_type_error_for_non_numeric_inputs(bad):
    c = Calculator()
    with pytest.raises(TypeError):
        c.add(bad)
    with pytest.raises(TypeError):
        c.subtract(bad)
    with pytest.raises(TypeError):
        c.multiply(bad)
    with pytest.raises(TypeError):
        c.power(bad)

@pytest.mark.parametrize("val", [0, -2, 2.5])
def test_supports_ints_and_floats(val):
    c = Calculator().add(val)
    assert math.isclose(c.get_answer(), val)

def test_power_with_zero_and_negative_exponents():
    c = Calculator().add(2)
    c.power(0)
    assert c.get_answer() == 1
    c.reset().add(2).power(-1)
    assert math.isclose(c.get_answer(), 0.5)
