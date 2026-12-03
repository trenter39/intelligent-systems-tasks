import re
from task_logging import print_section

def validate_ukr_postal_code(code):
    if re.fullmatch(r'^(?:0[1-9]|[1-9]\d)\d{3}', code):
        return True
    else:
        return False

postal_codes = [
    "01001",
    "33003",
    "00000",
    "78934",
    "10A48"
]

print_section("Task 7: checking the correctness of entering Ukrainian postal codes")
print(f"0. Input text: {postal_codes}")

print("1. Checking the input of postal codes:")
for code in postal_codes:
    if validate_ukr_postal_code(code):
        print(f"[{code}] - Correct Ukrainian postal code")
    else:
        print(f"[{code}] - Incorrect Ukrainian postal code")