from . import database

# import sys, os
# sys.path.append(os.path.dirname(os.path.dirname(__file__)))
# from core import database

def login(card_number, input_pin):
    user_data = database.get_user(card_number)

    if user_data:
        if user_data["pin"] == input_pin:
            return True

    return False