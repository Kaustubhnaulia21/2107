import unittest
from unittest.mock import patch, Mock
from src.bat_ui import BatUI


class TestBatUIScreen(unittest.TestCase):
    def setUp(self):
        self.app = BatUI(Mock())

    @patch("src.bat_ui.user_input.read_integer_range", return_value=1)
    def test_menu_pick_loan(self, _rng):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "LOAN ITEM")

    @patch("src.bat_ui.user_input.read_integer_range", return_value=2)
    def test_menu_pick_return(self, _rng):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "RETURN ITEM")

    @patch("src.bat_ui.user_input.read_integer_range", return_value=3)
    def test_menu_pick_search(self, _rng):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "SEARCH FOR PATRON")

    @patch("src.bat_ui.user_input.read_integer_range", return_value=4)
    def test_menu_pick_register(self, _rng):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "REGISTER PATRON")

    @patch("src.bat_ui.user_input.read_integer_range", return_value=5)
    def test_menu_pick_makerspace(self, _rng):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "ACCESS MAKERSPACE")

    @patch("src.bat_ui.user_input.read_integer_range", return_value=6)
    def test_menu_pick_quit(self, _rng):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "QUIT")

    @patch("src.user_input.read_integer_range", return_value=-1)
    def test_menu_pick_negative(self, _rng):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "MAIN MENU")

    @patch("src.user_input.read_integer_range", return_value=0)
    def test_menu_pick_zero(self, _rng):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "MAIN MENU")

    @patch("src.user_input.read_integer_range", return_value=7)
    def test_menu_pick_out_of_range(self, _rng):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "MAIN MENU")

    @patch("builtins.print")
    @patch("src.bat_ui.logic.process_return")
    @patch("src.bat_ui.user_input.read_integer")
    @patch("src.bat_ui.user_input.read_string")
    @patch("src.bat_ui.search.find_patron_by_name_and_age")
    def test_return_flow_final_screen(
        self, f_patron, r_string, r_int, _proc_ret, _prt
    ):
        pat = Mock()
        pat._name = "Alpha User"
        ln = Mock()
        ln._item._id = 2
        pat._loans = [ln]
        f_patron.return_value = pat
        r_string.return_value = "Alpha User"
        r_int.side_effect = [30, 9, -2, 2]
        self.app._current_screen = self.app._return_item
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "MAIN MENU")

    @patch("builtins.print")
    @patch("src.bat_ui.logic.process_return")
    @patch("src.bat_ui.user_input.read_integer")
    @patch("src.bat_ui.user_input.read_string")
    @patch("src.bat_ui.search.find_patron_by_name_and_age")
    def test_return_flow_integer_reads(
        self, f_patron, r_string, r_int, _proc_ret, _prt
    ):
        pat = Mock()
        pat._name = "Alpha User"
        ln = Mock()
        ln._item._id = 2
        pat._loans = [ln]
        f_patron.return_value = pat
        r_string.return_value = "Alpha User"
        r_int.side_effect = [30, 9, -2, 2]
        self.app._current_screen = self.app._return_item
        self.app.run_current_screen()
        self.assertEqual(4, r_int.call_count)


if __name__ == "__main__":
    unittest.main()