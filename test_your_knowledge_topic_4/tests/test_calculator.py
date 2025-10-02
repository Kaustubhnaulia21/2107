# Student name: kaustubh Singh Naulia
# Student ID:

import unittest

from calculator import Calculator

class TestCalculator(unittest.TestCase):
    def setUp(self):
        pass

    def test_initial_answer(self):
        calc = Calculator()
        self.assertEqual(0, calc.get_answer())
    
    # Addition tests with different scenarios
    def test_adding_single_positive_value(self):
        self.calc.add(42)
        self.assertEqual(self.calc.get_answer(), 42)
    
    def test_adding_multiple_values(self):
        self.calc.add(10).add(20).add(30)
        self.assertEqual(self.calc.get_answer(), 60)
    
    def test_adding_decimals(self):
        self.calc.add(1.5).add(2.3)
        self.assertAlmostEqual(self.calc.get_answer(), 3.8)
    
    def test_adding_negative_values(self):
        self.calc.add(-15).add(-25)
        self.assertEqual(self.calc.get_answer(), -40)
    
    # Subtraction tests
    def test_subtracting_from_initial_zero(self):
        self.calc.subtract(10)
        self.assertEqual(self.calc.get_answer(), -10)
    
    def test_subtracting_multiple_times(self):
        self.calc.add(100).subtract(30).subtract(20)
        self.assertEqual(self.calc.get_answer(), 50)
    
    def test_subtracting_negative_increases_value(self):
        self.calc.add(10).subtract(-5)
        self.assertEqual(self.calc.get_answer(), 15)
    
    def test_subtracting_decimal_values(self):
        self.calc.add(10.5).subtract(3.2)
        self.assertAlmostEqual(self.calc.get_answer(), 7.3)
    
    # Multiplication tests
    def test_multiplying_positive_values(self):
        self.calc.add(6).multiply(7)
        self.assertEqual(self.calc.get_answer(), 42)
    
    def test_multiplying_by_negative(self):
        self.calc.add(8).multiply(-3)
        self.assertEqual(self.calc.get_answer(), -24)
    
    def test_multiplying_negatives_gives_positive(self):
        self.calc.add(-5).multiply(-4)
        self.assertEqual(self.calc.get_answer(), 20)
    
    def test_multiplying_by_zero_gives_zero(self):
        self.calc.add(999).multiply(0)
        self.assertEqual(self.calc.get_answer(), 0)
    
    def test_multiplying_decimals(self):
        self.calc.add(2.5).multiply(4.0)
        self.assertAlmostEqual(self.calc.get_answer(), 10.0)
    
    # Power tests
    def test_power_of_two(self):
        self.calc.add(3).power(2)
        self.assertEqual(self.calc.get_answer(), 9)
    
    def test_power_of_three(self):
        self.calc.add(5).power(3)
        self.assertEqual(self.calc.get_answer(), 125)
    
    def test_power_of_zero_equals_one(self):
        self.calc.add(100).power(0)
        self.assertEqual(self.calc.get_answer(), 1)
    
    def test_power_with_negative_exponent(self):
        self.calc.add(4).power(-1)
        self.assertAlmostEqual(self.calc.get_answer(), 0.25)
    
    def test_power_of_fractional_exponent(self):
        self.calc.add(16).power(0.5)
        self.assertAlmostEqual(self.calc.get_answer(), 4.0)
    
    def test_negative_base_with_even_power(self):
        self.calc.add(-3).power(2)
        self.assertEqual(self.calc.get_answer(), 9)
    
    def test_negative_base_with_odd_power(self):
        self.calc.add(-3).power(3)
        self.assertEqual(self.calc.get_answer(), -27)
    
    # Reset tests
    def test_reset_returns_to_zero(self):
        self.calc.add(50).multiply(2).reset()
        self.assertEqual(self.calc.get_answer(), 0)
    
    def test_operations_after_reset(self):
        self.calc.add(100).reset().add(25)
        self.assertEqual(self.calc.get_answer(), 25)
    
    def test_multiple_resets(self):
        self.calc.add(10).reset().add(20).reset()
        self.assertEqual(self.calc.get_answer(), 0)
    
    # Method chaining tests
    def test_chain_addition_and_multiplication(self):
        result = self.calc.add(5).add(3).multiply(2).get_answer()
        self.assertEqual(result, 16)
    
    def test_chain_with_all_operations(self):
        result = self.calc.add(10).subtract(4).multiply(3).power(2).get_answer()
        self.assertEqual(result, 324)  # ((10-4)*3)^2 = 18^2 = 324
    
    def test_chain_with_reset_in_middle(self):
        result = self.calc.add(50).multiply(2).reset().add(7).get_answer()
        self.assertEqual(result, 7)
    
    # Complex calculation tests
    def test_calculate_average_scenario(self):
        # (100 + 200 + 300) / 3 = 200
        self.calc.add(100).add(200).add(300).multiply(1/3)
        self.assertAlmostEqual(self.calc.get_answer(), 200.0)
    
    def test_calculate_percentage(self):
        # 75% of 80 = 60
        self.calc.add(80).multiply(0.75)
        self.assertAlmostEqual(self.calc.get_answer(), 60.0)
    
    def test_compound_operations(self):
        # Start with 1000, subtract 100, multiply by 1.1 (10% increase)
        self.calc.add(1000).subtract(100).multiply(1.1)
        self.assertAlmostEqual(self.calc.get_answer(), 990.0)
    
    # Edge cases
    def test_very_large_numbers(self):
        self.calc.add(1e10).add(5e10)
        self.assertAlmostEqual(self.calc.get_answer(), 6e10)
    
    def test_very_small_decimals(self):
        self.calc.add(0.001).add(0.002)
        self.assertAlmostEqual(self.calc.get_answer(), 0.003)
    
    def test_mixing_large_and_small(self):
        self.calc.add(1000000).subtract(0.5)
        self.assertAlmostEqual(self.calc.get_answer(), 999999.5)

if __name__ == '__main__':
    unittest.main()