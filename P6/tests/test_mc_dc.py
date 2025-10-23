import unittest

from src.business_logic import can_borrow_carpentry_tool

"""
Decision basis for borrowing a carpentry tool

Let:
P = outstanding_fees > 0
Q = patron_age <= 18
R = patron_age >= 90

Borrowing is blocked when: P or Q or R

Truth table:
| P     | Q     | R     | Blocked |
|-------|-------|-------|---------|
| False | False | False | False   |
| False | False | True  | True    |
| False | True  | False | True    |
| True  | False | False | True    |
| True  | False | True  | True    |
| True  | True  | False | True    |

MC/DC minimal set that toggles each factor independently:
| Case | P     | Q     | R     | Blocked |
|------|-------|-------|-------|---------|
| C1   | False | False | False | False   |
| C2   | True  | False | False | True    |
| C3   | False | True  | False | True    |
| C4   | False | False | True  | True    |

Selected cases are implemented below.
"""


class TestCarpentryToolLoanMCDC(unittest.TestCase):
    # C1: P = False, Q = False, R = False -> Blocked = False -> should be allowed
    def test_allowed_when_clear_record_and_standard_age(self):
        self.assertTrue(
            can_borrow_carpentry_tool(
                outstanding_fees=0,
                patron_age=30,
                carpentry_tool_training=True,
                length_of_loan=7,
            )
        )

    # C2: P = True, Q = False, R = False -> Blocked = True -> should be denied
    def test_denied_due_to_outstanding_fees(self):
        self.assertFalse(
            can_borrow_carpentry_tool(
                outstanding_fees=5,
                patron_age=30,
                carpentry_tool_training=True,
                length_of_loan=7,
            )
        )

    # C3: P = False, Q = True, R = False -> Blocked = True -> should be denied
    def test_denied_for_young_patron(self):
        self.assertFalse(
            can_borrow_carpentry_tool(
                outstanding_fees=0,
                patron_age=15,
                carpentry_tool_training=True,
                length_of_loan=7,
            )
        )

    # C4: P = False, Q = False, R = True -> Blocked = True -> should be denied
    def test_denied_for_elderly_threshold(self):
        self.assertFalse(
            can_borrow_carpentry_tool(
                outstanding_fees=0,
                patron_age=95,
                carpentry_tool_training=True,
                length_of_loan=7,
            )
        )


if __name__ == "__main__":
    unittest.main()