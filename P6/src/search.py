'''
Author: Charlotte Pierce

Assignment code for FIT2107 Software Quality and Testing.
Not to be shared or distributed without permission.
'''


def find_patron_by_name(name, patron_data):
    found = []
    for patron in patron_data:
        if patron._name.lower() == name.lower():
            found.append(patron)
    return found


def find_patron_by_age(age, patron_data):
    found = []
    for patron in patron_data:
        if patron._age == age:
            found.append(patron)
    return found


def find_patron_by_name_and_age(name, age, patron_data):
    for patron in patron_data:
        if (patron._name.lower() == name.lower()) and (patron._age == age):
            return patron
    return None


def find_item_by_id(item_id, catalogue_data):
    found = None
    for item in catalogue_data:
        if item._id == item_id:
            found = item
    return found