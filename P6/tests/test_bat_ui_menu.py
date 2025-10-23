import unittest
from unittest.mock import patch, Mock
from src.bat_ui import BatUI


class MainMenuFlowTests(unittest.TestCase):
    """test top level menu navigation in BatUI."""

    def setUp(self):
        """create a ui backed by a mock data layer."""
        self.data_mgr = Mock()
        self.ui = BatUI(self.data_mgr)

    # accepted input paths

    @patch("src.bat_ui.user_input.read_integer_range", return_value=1)
    def test_choose_loan_item(self, _mock_read):
        """selecting 1 moves to loan item."""
        self.ui.run_current_screen()
        self.assertEqual("LOAN ITEM", self.ui.get_current_screen())

    @patch("src.bat_ui.user_input.read_integer_range", return_value=2)
    def test_choose_return_item(self, _mock_read):
        """selecting 2 moves to return item."""
        self.ui.run_current_screen()
        self.assertEqual("RETURN ITEM", self.ui.get_current_screen())

    @patch("src.bat_ui.user_input.read_integer_range", return_value=3)
    def test_choose_search_patron(self, _mock_read):
        """selecting 3 moves to search for patron."""
        self.ui.run_current_screen()
        self.assertEqual("SEARCH FOR PATRON", self.ui.get_current_screen())

    @patch("src.bat_ui.user_input.read_integer_range", return_value=4)
    def test_choose_register_patron(self, _mock_read):
        """selecting 4 moves to register patron."""
        self.ui.run_current_screen()
        self.assertEqual("REGISTER PATRON", self.ui.get_current_screen())

    @patch("src.bat_ui.user_input.read_integer_range", return_value=5)
    def test_choose_access_makerspace(self, _mock_read):
        """selecting 5 moves to access makerspace."""
        self.ui.run_current_screen()
        self.assertEqual("ACCESS MAKERSPACE", self.ui.get_current_screen())

    @patch("src.bat_ui.user_input.read_integer_range", return_value=6)
    def test_choose_quit(self, _mock_read):
        """selecting 6 moves to quit."""
        self.ui.run_current_screen()
        self.assertEqual("QUIT", self.ui.get_current_screen())

    # out of range or invalid paths

    @patch("src.user_input.read_integer_range", return_value=-1)
    def test_negative_entry_keeps_menu(self, _mock_read):
        """a negative choice keeps the ui on main menu."""
        self.ui.run_current_screen()
        self.assertEqual("MAIN MENU", self.ui.get_current_screen())

    @patch("src.user_input.read_integer_range", return_value=0)
    def test_zero_entry_keeps_menu(self, _mock_read):
        """zero does not navigate away from main menu."""
        self.ui.run_current_screen()
        self.assertEqual("MAIN MENU", self.ui.get_current_screen())

    @patch("src.user_input.read_integer_range", return_value=7)
    def test_above_range_keeps_menu(self, _mock_read):
        """seven is outside the valid range and keeps main menu."""
        self.ui.run_current_screen()
        self.assertEqual("MAIN MENU", self.ui.get_current_screen())


class ReturnItemWorkflowTests(unittest.TestCase):
    """exercise return flow when the user makes several invalid choices first."""

    def setUp(self):
        """new ui per test."""
        self.ui = BatUI(Mock())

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
        """
        1) prepare a patron with one loan.
        2) feed age, two bad indices, then a valid index.
        3) expect a return to main menu after a valid choice.
        """
        patron = Mock()
        patron._name = "Test Patron"

        loan = Mock()
        loan._item._id = 2
        patron._loans = [loan]

        # 1) search yields the patron. name input is stable.
        mock_find_patron.return_value = patron
        mock_read_string.return_value = "Test Patron"

        # 2) simulate repeated invalid inputs then a valid one.
        mock_read_integer.side_effect = [30, 9, -2, 2]

        # 3) start on the return item screen and run the flow.
        self.ui._current_screen = self.ui._return_item
        self.ui.run_current_screen()

        # outcomes: back to main menu and four integer reads.
        self.assertEqual("MAIN MENU", self.ui.get_current_screen())
        self.assertEqual(4, mock_read_integer.call_count)
        mock_process_return.assert_called_once()


if __name__ == "__main__":
    unittest.main()