import re
from task_logging import print_section

text = (
    "Сьогодні для web-розробки в IT найчастіше використовують JavaScript та Python. "
    "Для створення складних корпоративних систем обирають Java, "
    "а в розробці ігор лідирують C++ та C#. "
    "Дехто також вивчає мову Go або Ruby, щоб писати backend."
)

print_section("Task 3: obtaining a list of programming language names used in the text")
print(f"0. Input text: {text}")

languages_pattern = r'\b(?:Python|JavaScript|Java|C\+\+|C#|Rust|Go|Ruby)(?!\w)'
languages_list = re.findall(languages_pattern, text, re.IGNORECASE)
print("\n1. List of found programming languages:")
print(languages_list)