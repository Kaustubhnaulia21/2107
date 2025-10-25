'''
Author: Charlotte Pierce

Assignment code for FIT2107 Software Quality and Testing.
Not to be shared or distributed without permission.
'''

from src.bat_ui import BatUI
from src.data_mgmt import DataManager


class Bat:
    '''
    Initializes BAT data and drives the application loop.
    '''

    def run(self):
        '''
        Launch BAT.

        Create the data manager, build the UI with loaded data,
        then iterate through screens until the quit screen is reached.
        '''
        dm = DataManager()
        ui = BatUI(dm)

        while ui.get_current_screen() != "QUIT":
            ui.run_current_screen()

        # Execute the quit screen once after the loop ends
        ui.run_current_screen()