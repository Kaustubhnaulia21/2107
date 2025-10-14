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


def test_book_standard_ok():
    result = can_borrow("Book", 25, 14, 0.0, False, False)
    assert result is True

def test_reference_items_cannot_be_borrowed():
    result = can_borrow("ReferenceOnly", 30, 7, 0.0, False, False)
    assert result is False

def test_age_restricted_blocks_teen():
    result = can_borrow("AgeRestricted18Plus", 16, 7, 0.0, False, False)
    assert result is False

def test_kids_only_blocks_adult():
    result = can_borrow("KidsOnly", 25, 7, 0.0, False, False)
    assert result is False

def test_blocked_fees_cannot_borrow():
    result = can_borrow("DVD", 25, 7, 50.0, False, False)
    assert result is False

def test_over_max_length_not_allowed():
    result = can_borrow("Magazine", 25, 30, 0.0, False, False)
    assert result is False

# new training tests
def test_gardening_tool_needs_training():
    result = can_borrow("GardeningTool", 25, 7, 0.0, False, False)
    assert result is False

def test_gardening_tool_with_training_is_ok():
    result = can_borrow("GardeningTool", 25, 7, 0.0, True, False)
    assert result is True

def test_carpentry_tool_needs_training():
    result = can_borrow("CarpentryTool", 25, 7, 0.0, False, False)
    assert result is False

def test_carpentry_tool_with_training_is_ok():
    result = can_borrow("CarpentryTool", 25, 7, 0.0, False, True)
    assert result is True