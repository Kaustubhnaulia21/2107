
import unittest
from unittest.mock import patch, Mock, call
from src.bat_ui import BatUI
import src.user_input as user_input


class TestBatUISuite(unittest.TestCase):
    def setUp(self):
        self.ui = BatUI(Mock())

    # valid main menu choices

    @patch("src.bat_ui.user_input.read_integer_range", return_value=1)
    def test_choose_loan_item(self, _):
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "LOAN ITEM")

    @patch("src.bat_ui.user_input.read_integer_range", return_value=2)
    def test_choose_return_item(self, _):
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "RETURN ITEM")

    @patch("src.bat_ui.user_input.read_integer_range", return_value=3)
    def test_choose_search_patron(self, _):
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "SEARCH FOR PATRON")

    @patch("src.bat_ui.user_input.read_integer_range", return_value=4)
    def test_choose_register_patron(self, _):
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "REGISTER PATRON")

    @patch("src.bat_ui.user_input.read_integer_range", return_value=5)
    def test_choose_access_makerspace(self, _):
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "ACCESS MAKERSPACE")

    @patch("src.bat_ui.user_input.read_integer_range", return_value=6)
    def test_choose_quit(self, _):
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "QUIT")

    # invalid or out of range choices

    @patch("src.user_input.read_integer_range", return_value=-1)
    def test_negative_entry_keeps_menu(self, _):
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")

    @patch("src.user_input.read_integer_range", return_value=0)
    def test_zero_entry_keeps_menu(self, _):
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")

    @patch("src.user_input.read_integer_range", return_value=7)
    def test_above_range_keeps_menu(self, _):
        self.ui.run_current_screen()
        self.assertEqual(self.ui.get_current_screen(), "MAIN MENU")

    # return item flow with repeated invalid selections then a valid one
    @patch("builtins.print")
    @patch("src.bat_ui.logic.process_return")
    @patch("src.bat_ui.user_input.read_integer")
    @patch("src.bat_ui.user_input.read_string")
    @patch("src.bat_ui.search.find_patron_by_name_and_age")
    def test_reprompt_until_valid_selection(
        self,
        mock_find_patron,
        mock_read_string,
        mock_read_integer,
        mock_process_return,
        _mock_print,
    ):
        patron = Mock()
        loan = Mock()
        loan._item = Mock()
        loan._item._id = 2
        patron._name = "Test Patron"
        patron._loans = [loan]

        mock_find_patron.return_value = patron
        mock_read_string.return_value = "Test Patron"
        mock_read_integer.side_effect = [30, 9, -2, 2]

        self.ui._current_screen = self.ui._return_item
        self.ui.run_current_screen()

        # one assert that checks final screen, read count, and that a return was processed
        self.assertEqual(
            (self.ui.get_current_screen(), mock_read_integer.call_count, mock_process_return.call_count),
            ("MAIN MENU", 4, 1),
        )

    # lower level: read_integer_range reprompt behavior
    @patch.object(user_input, "input", side_effect=["nope", "0", "7", "3"])
    @patch.object(user_input, "print")
    def test_read_integer_range_reprompts_until_valid(self, mock_print, _mock_input):
        result = user_input.read_integer_range("Pick 1..6: ", 1, 6)
        range_msg = "Please enter a value between 1 and 6"
        range_count = sum(1 for c in mock_print.call_args_list if c == call(range_msg))
        whole_num_seen = any(c == call("Please enter a whole number.") for c in mock_print.call_args_list)

        # one assert that captures result, number of calls to input, range message count, and whole number prompt presence
        self.assertEqual(
            (result, user_input.input.call_count, range_count, whole_num_seen),
            (3, 4, 2, True),
        )


if __name__ == "__main__":
    unittest.main()