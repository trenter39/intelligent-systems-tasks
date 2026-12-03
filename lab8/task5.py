import re
from task_logging import print_section

text = (
    "33334 333 123 2334 "
    "1552 95551 "
    "55 585 "
    "55559 "
    "1234 "
)

print_section("Task 5: finding numbers in which sequences of the digit 5 appear from 2 to 3 characters long")
print(f"0. Input text: {text}")

pattern = r'\b(?=\d*(?<!5)5{2,3}(?!5))\d+\b'
numbers_list = re.findall(pattern, text)
print(f"1. Found numbers (where sequences of '5' appear from 2 to 3 characters long): {numbers_list}")