import unittest
from unittest.mock import patch, Mock
from src.bat_ui import BatUI


class TestBatUIScreen(unittest.TestCase):
    def setUp(self):
        self.app = BatUI(Mock())

    def _run_return_flow(self):
        with patch("builtins.print") as _prt, \
             patch("src.bat_ui.logic.process_return") as proc_ret, \
             patch("src.bat_ui.user_input.read_integer") as r_int, \
             patch("src.bat_ui.user_input.read_string") as r_str, \
             patch("src.bat_ui.search.find_patron_by_name_and_age") as f_patron, \
             patch("src.bat_ui.user_input.read_integer_range") as r_menu:
            r_menu.return_value = 2
            pat = Mock()
            pat._name = "Alpha User"
            ln = Mock()
            ln._item._id = 2
            pat._loans = [ln]
            r_str.side_effect = ["", "   ", "Alpha User"]
            f_patron.side_effect = [None, None, pat]
            r_int.side_effect = [30, 9, -2, 2]
            self.app.run_current_screen()
            self.app.run_current_screen()
            return {
                "final_screen": self.app.get_current_screen(),
                "name_prompts": r_str.call_count,
                "int_reads": r_int.call_count,
                "processed": proc_ret.call_count,
            }

    @patch("src.bat_ui.user_input.read_integer_range", return_value=1)
    def test_menu_pick_loan(self, _):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "LOAN ITEM")

    @patch("src.bat_ui.user_input.read_integer_range", return_value=2)
    def test_menu_pick_return(self, _):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "RETURN ITEM")

    @patch("src.bat_ui.user_input.read_integer_range", return_value=3)
    def test_menu_pick_search(self, _):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "SEARCH FOR PATRON")

    @patch("src.bat_ui.user_input.read_integer_range", return_value=4)
    def test_menu_pick_register(self, _):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "REGISTER PATRON")

    @patch("src.bat_ui.user_input.read_integer_range", return_value=5)
    def test_menu_pick_makerspace(self, _):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "ACCESS MAKERSPACE")

    @patch("src.bat_ui.user_input.read_integer_range", return_value=6)
    def test_menu_pick_quit(self, _):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "QUIT")

    @patch("src.bat_ui.user_input.read_integer_range", return_value=-1)
    def test_menu_pick_negative(self, _):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "MAIN MENU")

    @patch("src.bat_ui.user_input.read_integer_range", return_value=0)
    def test_menu_pick_zero(self, _):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "MAIN MENU")

    @patch("src.bat_ui.user_input.read_integer_range", return_value=7)
    def test_menu_pick_out_of_range(self, _):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "MAIN MENU")

    @patch("builtins.print")
    @patch("src.bat_ui.user_input.read_string", side_effect=["", "abc", "0", "5"])
    def test_read_integer_range_multiple_invalid_then_valid(self, _rstr, _prt):
        self.app.run_current_screen()
        self.assertEqual(self.app.get_current_screen(), "ACCESS MAKERSPACE")

    @patch("src.bat_ui.user_input.read_string", side_effect=["0", "7", "abc", "1"])
    def test_reprompting_occurs_inside_read_integer_range(self, mock_read_string):
        self.app.run_current_screen()
        self.assertEqual(mock_read_string.call_count, 4)


if __name__ == "__main__":
    unittest.main()