'''
Author: Charlotte Pierce

Assignment code for FIT2107 Software Quality and Testing.
Not to be shared or distributed without permission.
'''

import json


class BorrowableItem:
    '''
    Model for any loanable AAL item.
    Tracks ID, name, type ("Book", "Gardening tool", "Carpentry tool"),
    year, quantity owned, and quantity on loan.
    '''

    def __init__(self):
        '''
        Start with placeholder values prior to loading real data.
        '''
        self._id = "NO DATA LOADED"
        self._name = "NO DATA LOADED"
        self._type = "NO DATA LOADED"
        self._year = "NO DATA LOADED"
        self._number_owned = "NO DATA LOADED"
        self._on_loan = "NO DATA LOADED"

    def load_data(self, json_record):
        '''
        Populate fields from a JSON record.
        Expects keys: item_id, item_name, item_type, year, number_owned, on_loan.
        '''
        self._id = int(json_record["item_id"])
        self._name = json_record["item_name"]
        self._type = json_record["item_type"]
        self._year = int(json_record["year"])
        self._number_owned = int(json_record["number_owned"])
        self._on_loan = int(json_record["on_loan"])

    def __str__(self):
        '''
        Return the human-readable description used by the UI.
        '''
        lines = (
            f"Item {self._id}: {self._name} ({self._type})",
            f"Year: {self._year}",
            f"{self._on_loan}/{self._number_owned} on loan",
        )
        return "\n".join(lines)