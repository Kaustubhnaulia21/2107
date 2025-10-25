'''
Author: Charlotte Pierce

Assignment code for FIT2107 Software Quality and Testing.
Not to be shared or distributed without permission.
'''

from datetime import date, timedelta
from src.loan import Loan


def type_of_patron(age):
    '''
    Map an age to a patron category.

    Args:
        age (int): age in years.

    Returns:
        One of "ERROR", "Minor", "Adult", "Elderly" based on:
        < 0 -> "ERROR"
        0 to 17 -> "Minor"
        18 to 89 -> "Adult"
        90+ -> "Elderly"
    '''
    if age < 0:
        return "ERROR"
    if age < 18:
        return "Minor"
    if age < 90:
        return "Adult"
    return "Elderly"


def can_borrow(type_of_item, patron_age, length_of_loan, outstanding_fees,
               gardening_tool_training, carpentry_tool_training):
    '''
    Top level loan eligibility check.

    Args:
        type_of_item (str): "Book", "Gardening tool", or "Carpentry tool".
        patron_age (int): age of the patron.
        length_of_loan (int): requested length in days.
        outstanding_fees (float): fees before age discount.
        gardening_tool_training (bool): completion status.
        carpentry_tool_training (bool): completion status.

    Returns:
        bool: True if allowed, otherwise False. Returns False for unknown item types.
    '''
    dispatch = {
        "Book": lambda: can_borrow_book(patron_age, length_of_loan, outstanding_fees),
        "Gardening tool": lambda: can_borrow_gardening_tool(
            patron_age, length_of_loan, outstanding_fees, gardening_tool_training
        ),
        "Carpentry tool": lambda: can_borrow_carpentry_tool(
            patron_age, length_of_loan, outstanding_fees, carpentry_tool_training
        ),
    }
    check = dispatch.get(type_of_item)
    return check() if check else False


def can_borrow_book(patron_age, length_of_loan, outstanding_fees):
    '''
    Decide if a book loan is permitted.

    Rules:
      up to 8 weeks allowed
      must owe zero after discount
    '''
    if length_of_loan >= 56:
        return False

    discount = calculate_discount(patron_age)
    fees_owed = outstanding_fees - (outstanding_fees * (discount / 100))

    if fees_owed > 0:
        return False
    return True


def can_borrow_gardening_tool(patron_age, length_of_loan, outstanding_fees, gardening_tool_training):
    '''
    Decide if a gardening tool loan is permitted.

    Rules:
      up to 4 weeks allowed
      training required
      must owe zero after discount
    '''
    discount = calculate_discount(patron_age)
    fees_owed = outstanding_fees - (outstanding_fees * (discount / 100))
    if fees_owed > 0:
        return False

    if length_of_loan > 28:
        return False

    return gardening_tool_training


def can_borrow_carpentry_tool(patron_age, length_of_loan, outstanding_fees, carpentry_tool_training):
    '''
    Decide if a carpentry tool loan is permitted.

    Rules:
      up to 2 weeks allowed
      training required
      adult only
      must owe zero after discount
    '''
    discount = calculate_discount(patron_age)
    fees_owed = outstanding_fees - (outstanding_fees * (discount / 100))

    if (fees_owed > 0) or (patron_age <= 18) or (patron_age >= 90):
        return False

    if length_of_loan > 14:
        return False

    return carpentry_tool_training


def can_use_makerspace(patron_age, outstanding_fees, makerspace_training):
    '''
    Determine makerspace access.

    Requirements:
      completed training
      adult patron
      zero owed after discount
    '''
    result = makerspace_training
    category = type_of_patron(patron_age)
    fees_owed = outstanding_fees

    if category == "ERROR":
        result = False
    elif category in ("Elderly", "Minor"):
        result = False
    else:
        discount = calculate_discount(patron_age)
        fees_owed -= outstanding_fees * (discount / 100)

    if (result is True) and (fees_owed > 0):
        result = False

    return result


def calculate_discount(age):
    '''
    Age based discount schedule.

    Returns:
        int or "ERROR" for invalid age.
        < 0 -> "ERROR"
        0 to 49 -> 0
        50 to 64 -> 10
        65 to 89 -> 15
        90+ -> 100
    '''
    if age < 0:
        return "ERROR"
    if age < 50:
        return 0
    if age < 65:
        return 10
    if age < 90:
        return 15
    return 100


def process_return(patron, item_id):
    '''
    Apply an item return.

    Side effects:
      remove the loan from patron
      reduce the item's on loan count
    '''
    to_return = patron.find_loan(item_id)
    to_return._item._on_loan - 1
    patron._loans.remove(to_return)


def process_loan(patron, item, length_of_loan):
    '''
    Apply an item loan if allowed.

    On success:
      create a Loan with due date
      attach to patron
      increase the item's on loan count
    '''
    due_date = date.today() + timedelta(days=length_of_loan)

    if can_borrow(
        item._type,
        patron._age,
        length_of_loan,
        patron._outstanding_fees,
        patron._gardening_tool_training,
        patron._carpentry_tool_training,
    ):
        new_loan = Loan(item, due_date)
        patron._loans.append(new_loan)
        item._on_loan += 1
        return True
    return False