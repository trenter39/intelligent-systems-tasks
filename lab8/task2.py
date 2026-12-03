import re
from task_logging import print_section

text = "Яблуко банан апельсин груша абрикос слива"

print_section("Task 2: obtaining lists of characters without spaces, characters of the first two letters of each word, without characters 'а' and 'б'")
print(f"0. Input text: {text}")

chars_list = re.findall(r'\S', text)
print(f"1. List of characters without spaces:\n{chars_list}")

first_two_letters = re.findall(r"(?<![\w'])\w{1,2}", text)
print(f"2. First two letters of each word:\n{first_two_letters}")

chars_filtered = [char for char in chars_list if char.lower() not in ['а', 'б']]
print(f'3. Characters except "а" and "б":\n{chars_filtered}')