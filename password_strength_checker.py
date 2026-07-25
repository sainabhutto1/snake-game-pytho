import re


def check_password_strength(password):
    length = len(password)

    # Check for character types
    has_upper = re.search(r'[A-Z]', password) is not None
    has_lower = re.search(r'[a-z]', password) is not None
    has_number = re.search(r'[0-9]', password) is not None
    has_symbol = re.search(r'[\W_]', password) is not None  # non-word characters

    # Determine password strength
    if length < 6:
        return "Weak Password"

    if length >= 6 and (has_lower and has_number):
        if length >= 8 and has_upper and has_symbol:
            return "Strong Password"
        return "Medium Password"

    if length >= 8 and has_upper and has_lower and has_number and has_symbol:
        return "Strong Password"

    return "Weak Password"

# Get password input from user
password_input = input("Enter your password: ")
strength = check_password_strength(password_input)
print(strength)