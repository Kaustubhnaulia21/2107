'''
Author: Charlotte Pierce

Assignment code for FIT2107 Software Quality and Testing.
Not to be shared or distributed without permission.
'''

import json
import sys

from src.patron import Patron
from src.borrowable_item import BorrowableItem
import src.config as config


class DataManager:
    '''
    Handles loading and saving for both catalogue items and patrons.
    '''

    def __init__(self):
        '''
        Build a manager and immediately load data from files named in config.
        '''
        self._catalogue_data = None
        self.load_catalogue()

        self._patron_data = None
        self.load_patrons()

    def register_patron(self, patron_name, patron_age):
        '''
        Create and store a new patron record.

        Assumes the incoming name and age pair is unique.
        Assigns the next available ID and starts with zero loans and no training.
        '''
        next_id = max(self._patron_data, key=lambda p: p._id)._id + 1

        p = Patron()
        p.set_new_patron_data(next_id, patron_name, patron_age)
        self._patron_data.append(p)

    def load_patrons(self):
        '''
        Read patrons from disk using the file path from config.
        On failure, print an error message and exit.
        '''
        try:
            with open(config.PATRON_DATA, 'r', encoding='utf-8') as fh:
                raw = json.load(fh)

            loaded = []
            for rec in raw:
                p = Patron()
                p.load_data(rec, self._catalogue_data)
                loaded.append(p)

            self._patron_data = loaded

        except Exception as exc:
            print(f"ERROR LOADING PATRON DATA: {type(exc).__name__}: {exc}")
            sys.exit(1)

    def save_patrons(self):
        '''
        Write patrons to disk using the file path from config.
        Existing content is replaced.
        '''
        with open(config.PATRON_DATA, 'w', encoding='utf-8') as fh:
            fh.write("[")
            for idx, patron in enumerate(self._patron_data):
                fh.write(json.dumps(patron, cls=self.PatronEncoder))
                if idx != len(self._patron_data) - 1:
                    fh.write(",")
            fh.write("]")

    def load_catalogue(self):
        '''
        Read catalogue items from disk using the file path from config.
        On failure, print an error message and exit.
        '''
        try:
            with open(config.CATALOGUE_DATA, 'r', encoding='utf-8') as fh:
                raw = json.load(fh)

            items = []
            for rec in raw:
                it = BorrowableItem()
                it.load_data(rec)
                items.append(it)

            self._catalogue_data = items

        except Exception as exc:
            print(f"ERROR LOADING CATALOGUE DATA: {type(exc).__name__}: {exc}")
            sys.exit(1)

    def save_catalogue(self):
        '''
        Write catalogue items to disk using the file path from config.
        Existing content is replaced.
        '''
        with open(config.CATALOGUE_DATA, 'w', encoding='utf-8') as fh:
            fh.write("[")
            for idx, item in enumerate(self._catalogue_data):
                fh.write(json.dumps(item, cls=self.BorrowableItemEncoder))
                if idx != len(self._catalogue_data) - 1:
                    fh.write(",")
            fh.write("]")

    # -------------------------------------------------------------------------
    # JSON ENCODERS
    # -------------------------------------------------------------------------
    class PatronEncoder(json.JSONEncoder):
        '''
        Convert a Patron instance to a JSON serializable dict.
        '''
        def default(self, obj):
            if isinstance(obj, Patron):
                return {
                    "patron_id": obj._id,
                    "name": obj._name,
                    "age": obj._age,
                    "outstanding_fees": obj._outstanding_fees,
                    "gardening_tool_training": obj._gardening_tool_training,
                    "carpentry_tool_training": obj._carpentry_tool_training,
                    "makerspace_training": obj._makerspace_training,
                    "loans": [
                        {
                            "item": loan._item._id,
                            "due": loan._due_date.strftime('%d/%m/%Y'),
                        }
                        for loan in obj._loans
                    ],
                }
            return super().default(obj)

    class BorrowableItemEncoder(json.JSONEncoder):
        '''
        Convert a BorrowableItem instance to a JSON serializable dict.
        '''
        def default(self, obj):
            if isinstance(obj, BorrowableItem):
                return {
                    "item_id": obj._id,
                    "item_name": obj._name,
                    "item_type": obj._type,
                    "year": obj._year,
                    "number_owned": obj._number_owned,
                    "on_loan": obj._on_loan,
                }
            return super().default(obj)