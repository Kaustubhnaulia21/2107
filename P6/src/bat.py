from src.bat_ui import BatUI
from src.data_mgmt import DataManager


class Bat():
    '''
    This class is responsible for initialising BAT data and executing
    the BAT software.
    '''

    def run(self):
        data_manager = DataManager()

        ui = BatUI(data_manager)
        while ui.get_current_screen() != "QUIT":
            ui.run_current_screen()

        ui.run_current_screen()  # run the quit screen