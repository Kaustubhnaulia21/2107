import unittest
from src.business_logic import can_use_makerspace

"""
Path coverage notes for can_use_makerspace (approx. lines 135 to 164)

Conditions observed:
- makerspace_training (boolean)
- patron_age bucket: ERROR (invalid), Minor, Adult
- outstanding_fees after any adjustments

Outcome rule of thumb:
Access is denied if training is missing or if fees remain positive or if age bucket blocks access.

Enumerated paths considered
| Path | Training | PatronType       | Fees > 0 | Outcome | Line trace (coarse)             | Feasibility |
|:----:|:--------:|:----------------:|:--------:|:-------:|:--------------------------------|:-----------:|
| P1   | True     | ERROR            | True     | False   | 135 148 150 151 153 154 161 162 164 | not feasible
| P2   | True     | ERROR            | True     | False   | 135 148 150 151 153 154 161 164     | feasible
| P3   | True     | Elderly or Minor | True     | False   | 135 148 150 151 153 155 156 161 162 164 | not feasible
| P4   | True     | Elderly or Minor | True     | False   | 135 148 150 151 153 155 156 161 164     | feasible
| P5   | True     | Adult            | True     | False   | 135 148 150 151 153 155 158 159 161 162 164 | feasible
| P6   | True     | Adult            | True     | False   | 135 148 150 151 153 155 158 159 161 164     | feasible if fees remain > 0

Minimal set chosen for tests
| Path | Training | PatronType       | Fees > 0 | Outcome |
|:----:|:--------:|:----------------:|:--------:|:-------:|
| P2   | True     | ERROR            | True     | False   |
| P4   | True     | Minor            | True     | False   |
| P5   | True     | Adult            | True     | False   |s
| P6   | True     | Adult            | False    | True    |
"""


class TestCanUseMakerspacePaths(unittest.TestCase):
    def test_p2_error_type(self):
        """
        P2 feasible: Training True, invalid age bucket (ERROR), positive fees.
        Expect False.
        """
        patron_age = -1            # represents invalid input
        outstanding_fees = 5.00
        makerspace_training = True

        result = can_use_makerspace(patron_age, outstanding_fees, makerspace_training)
        self.assertFalse(result, f"P2: expected False for invalid age input {patron_age}.")

    def test_p4_minor_type(self):
        """
        P4 feasible: Training True, Minor, positive fees.
        Expect False.
        """
        patron_age = 10
        outstanding_fees = 5.00
        makerspace_training = True

        result = can_use_makerspace(patron_age, outstanding_fees, makerspace_training)
        self.assertFalse(result, f"P4: expected False for minor with fees. Age {patron_age}.")

    def test_p5_adult_fees_still_positive_after_discount(self):
        """
        P5 feasible: Training True, Adult, discount applied but fees remain > 0.
        Example: age 55 qualifies for 10 percent discount on 5.00 which leaves 4.50.
        Expect False since fees remain positive.
        """
        patron_age = 55
        outstanding_fees = 5.00
        makerspace_training = True

        result = can_use_makerspace(patron_age, outstanding_fees, makerspace_training)
        self.assertFalse(result, "P5: expected False when discounted fees remain above zero.")

    def test_p6_adult_no_fees_after_adjustments(self):
        """
        P6 feasible: Training True, Adult, fees are not greater than zero after any adjustment.
        Use zero fees as a straightforward case.
        Expect True.
        """
        patron_age = 50
        outstanding_fees = 0.00
        makerspace_training = True

        result = can_use_makerspace(patron_age, outstanding_fees, makerspace_training)
        self.assertTrue(result, "P6: expected True when no fees are owed.")

if __name__ == "__main__":
    unittest.main()