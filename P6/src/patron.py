'''
Author: Charlotte Pierce

Assignment code for FIT2107 Software Quality and Testing.
Not to be shared or distributed without permission.
'''

import json
from datetime import datetime

from src.loan import Loan
import src.search as search


class Patron:
    '''
    Data model for an AAL patron.

    Fields include:
    - unique ID
    - name
    - age (years)
    - outstanding fees before discount
    - training completions for gardening tools, carpentry tools, and makerspace
    - active loans (list of Loan)
    '''

    def __init__(self):
        '''
        Start with placeholder values until real data is provided.
        '''
        self._loans = []
        self._id = "NO DATA LOADED"
        self._name = "NO DATA LOADED"
        self._age = "NO DATA LOADED"
        self._outstanding_fees = "NO DATA LOADED"
        self._gardening_tool_training = "NO DATA LOADED"
        self._carpentry_tool_training = "NO DATA LOADED"
        self._makerspace_training = "NO DATA LOADED"

    def load_data(self, json_record, library_catalogue):
        '''
        Populate this patron from a JSON record and a catalogue.
        Sets ID, name, age, fees, training flags, and loans.
        '''
        self._loans = self.load_loans(json_record["loans"], library_catalogue)
        self._id = int(json_record["patron_id"])
        self._name = json_record["name"]
        self._age = int(json_record["age"])
        self._outstanding_fees = float(json_record["outstanding_fees"])
        self._gardening_tool_training = bool(json_record["gardening_tool_training"])
        self._carpentry_tool_training = bool(json_record["carpentry_tool_training"])
        self._makerspace_training = bool(json_record["makerspace_training"])

    def load_loans(self, loans_json, library_catalogue):
        '''
        Build the list of Loan objects from JSON.
        '''
        loans = []
        for entry in loans_json:
            item_id = int(entry["item"])
            item = search.find_item_by_id(item_id, library_catalogue)
            if item is not None:
                due = datetime.strptime(entry["due"], '%d/%m/%Y')
                loans.append(Loan(item, due))
        return loans

    def find_loan(self, item_id):
        '''
        Return the Loan for a given item ID, or None if absent.
        '''
        for loan in self._loans:
            if loan._item._id == item_id:
                return loan
        return None

    def set_new_patron_data(self, id, name, age):
        '''
        Set a new patron's core details and reset fees and training.
        '''
        self._id = id
        self._name = name
        self._age = age
        self._outstanding_fees = 0.0
        self._gardening_tool_training = False
        self._carpentry_tool_training = False
        self._makerspace_training = False

    def __str__(self):
        '''
        Format a human readable summary that matches existing UI output.
        '''
        parts = [f"Patron {self._id}: {self._name} (aged {self._age})"]
        parts.append(f"Outstanding fees: ${self._outstanding_fees}")

        if not (self._gardening_tool_training or self._carpentry_tool_training or self._makerspace_training):
            parts.append("Completed training: NONE")
        else:
            parts.append("Completed training:")
            if self._gardening_tool_training:
                parts.append(" - gardening tools")
            if self._carpentry_tool_training:
                parts.append(" - carpentry tools")
            if self._makerspace_training:
                parts.append(" - makerspace")

        if len(self._loans) == 0:
            parts.append("No current loans")
        else:
            if len(self._loans) == 1:
                parts.append("1 active loan:")
            else:
                parts.append(f"{len(self._loans)} active loans:")
            for loan in self._loans:
                parts.append(f" - {str(loan)}")

        return "\n".join(parts)