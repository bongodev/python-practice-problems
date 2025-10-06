# Problem-9: Password Validator (Security Utility)
# Build a validator that checks for minimum length, uppercase, lowercase, number, and special character.
# Hint: Use regex or manual checks with any().

import re

def validate_password(password):
    if (len(password) >= 8 and
        re.search(r"[A-Z]", password) and
        re.search(r"[a-z]", password) and
        re.search(r"[0-9]", password) and
        re.search(r"[@$!%*?&]", password)):
        return True
    return False

if __name__ == "__main__":
    print(validate_password("StrongPass1!"))  # True
    print(validate_password("weak"))          # False
