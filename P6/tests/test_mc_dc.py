import unittest

from src.business_logic import can_borrow_carpentry_tool

"""
Decision basis for borrowing a carpentry tool

Base decision:
D = P or Q or R

Atoms:
P = outstanding_fees > 0
Q = patron_age <= 18
R = patron_age >= 90

Baseline choice
We keep the only False decision row as the base because it lets each atom flip D on its own while the others stay fixed.

| Case | P | Q | R | D |
|------|---|---|---|---|
| C1   | F | F | F | F |

Independence pairs built from the same base row

- Prove P has an independent effect
  Pair C1 with a row that changes only P

| Pair | P | Q | R | D |
|------|---|---|---|---|
| C1   | F | F | F | F |
| C2   | T | F | F | T |

- Prove Q has an independent effect
  Pair C1 with a row that changes only Q

| Pair | P | Q | R | D |
|------|---|---|---|---|
| C1   | F | F | F | F |
| C3   | F | T | F | T |

- Prove R has an independent effect
  Pair C1 with a row that changes only R

| Pair | P | Q | R | D |
|------|---|---|---|---|
| C1   | F | F | F | F |
| C4   | F | F | T | T |

Minimal MC/DC set
Each atom is shown to change D while the other atoms are held constant. This gives N+1 tests for N=3 atoms.

| Selected cases |
|----------------|
| { C1, C2, C3, C4 } |

Why other rows are not needed
Rows with two or three True atoms do not add a new independence proof once the three pairs above exist.

Test data choices that keep other logic neutral
- length_of_loan set to 7 or 14 to avoid the separate length check
- carpentry_tool_training set to True so training does not control D
- ages chosen so discount does not distort P when P must be False or True on purpose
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