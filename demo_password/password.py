
def is_valid_password(password):
    has_minimum_length = len(password) >= 8
    has_number = any(character.isdigit() for character in password)
    has_no_spaces = " " not in password

    return has_minimum_length and has_number and has_no_spaces
