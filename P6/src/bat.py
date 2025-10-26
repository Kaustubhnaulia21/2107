'''
Author: Charlotte Pierce

Assignment code for FIT2107 Software Quality and Testing.
Not to be shared or distributed without permission.
'''

from src.bat_ui import BatUI
from src.data_mgmt import DataManager


class Bat:
    '''
    Initialises BAT data and runs the BAT software.
    '''

    def run(self):
        '''
        Run BAT.
        '''
        data_manager = DataManager()
        ui = BatUI(data_manager)
        while ui.get_current_screen() != "QUIT":
            ui.run_current_screen()
        ui.run_current_screen()  # run the quit screen


if __name__ == "__main__":
    Bat().run()