"""
The method you are testing is:
    can_borrow(item_type, patron_age, length_of_loan, outstanding_fees, gardening_training, carpentry_training)

The data type of each parameter is:
- item_type: string
- patron_age: integer
- length_of_loan: integer
- outstanding_fees: float
- gardening_training: boolean
- carpentry_training: boolean

You can assume that the can_borrow method is already imported into this python module,
so you can call "can_borrow" directly.

Author: Kaustubh Singh Naulia
Student ID: 35667907
"""
import unittest

class TestCanBorrow(unittest.TestCase):
    # Simple happy path
    def test_book_standard_ok(self):
        actual = can_borrow("Book", 25, 14, 0.0, False, False)
        self.assertTrue(actual, "Book with standard loan and no fees should be allowed")

    # Category rules
    def test_reference_items_cannot_be_borrowed(self):
        actual = can_borrow("ReferenceOnly", 30, 7, 0.0, False, False)
        self.assertFalse(actual, "ReferenceOnly items should not be borrowable")

    def test_age_restricted_blocks_teen(self):
        actual = can_borrow("AgeRestricted18Plus", 16, 7, 0.0, False, False)
        self.assertFalse(actual, "Teen should not borrow 18 plus items")

    def test_kids_only_blocks_adult(self):
        actual = can_borrow("KidsOnly", 25, 7, 0.0, False, False)
        self.assertFalse(actual, "Adult should not borrow kids only items")

    # Account and loan constraints
    def test_blocked_fees_cannot_borrow(self):
        actual = can_borrow("DVD", 25, 7, 50.0, False, False)
        self.assertFalse(actual, "Blocked fees should prevent borrowing")

    def test_over_max_length_not_allowed(self):
        actual = can_borrow("Magazine", 25, 30, 0.0, False, False)
        self.assertFalse(actual, "Over max loan length should prevent borrowing")

    # Training constraints
    def test_gardening_tool_needs_training(self):
        actual = can_borrow("GardeningTool", 25, 7, 0.0, False, False)
        self.assertFalse(actual, "Gardening tool needs completed training")

    def test_gardening_tool_with_training_is_ok(self):
        actual = can_borrow("GardeningTool", 25, 7, 0.0, True, False)
        self.assertTrue(actual, "Gardening tool with training should be allowed")

    def test_carpentry_tool_needs_training(self):
        actual = can_borrow("CarpentryTool", 25, 7, 0.0, False, False)
        self.assertFalse(actual, "Carpentry tool needs completed training")

    def test_carpentry_tool_with_training_is_ok(self):
        actual = can_borrow("CarpentryTool", 25, 7, 0.0, False, True)
        self.assertTrue(actual, "Carpentry tool with training should be allowed")


if __name__ == "__main__":
    unittest.main()