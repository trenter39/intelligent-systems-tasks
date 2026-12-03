import re
from task_logging import print_section

text = (
    "Сьогодні 08.04.2026, час 13:51:41 "
    "Через місяць, 15 днів та 4 години буде 23-05-2026, 17:51:23 "
    "Якщо повернутись до початку року минулого року, то дата буде наступна: 01.01.2025 00:00:00 "
)

print_section("Task 6: obtaining lists of time, dates, hours, and years from the text")
print(f"0. Input text: {text}")

time_pattern = r'\b(?:[01]\d|2[0-3]):[0-5]\d:[0-5]\d\b'
times_list = re.findall(time_pattern, text)
print(f"1. List of times: {times_list}")

date_pattern = r'\b\d{2}[./-]\d{2}[./-]\d{4}\b'
dates_list = re.findall(date_pattern, text)
print(f"2. List of dates: {dates_list}")

hours_pattern = r'\b([01]\d|2[0-3]):[0-5]\d:[0-5]\d\b'
hours_list = re.findall(hours_pattern, text)
print(f"3. List of hours: {hours_list}")

years_pattern = r'\b\d{2}[./-]\d{2}[./-](\d{4})\b'
years_list = re.findall(years_pattern, text)
print(f"4. List of years: {years_list}")