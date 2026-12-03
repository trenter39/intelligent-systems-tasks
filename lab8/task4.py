import re
from task_logging import print_section

text = """
1. Іван Петренко - ivan.petrenko@gmail.com
2. Олена Ковальчук - olena.kovalchuk32@next.com
3. Максим Шевчук - maksym87.shevchuk@yahoo.com
4. Наталія Бондар - nataliia.bondar21@hotmail.com
5. Андрій Мельник - andrii.melnyk832@ukr.net
6. Тетяна Савчук - tetiana.savchuk@knutd.edu.ua
7. Сергій Ткаченко - serhii.tkachenko@icloud.com
8. Ірина Мороз - iryna.moroz96@mail.com
9. Володимир Кравець - volodymyr.kravets@protonmail.com
10. Марина Олійник - maryna.oliinyk@mon.gov.ua
"""

print_section("Task 4: obtaining domains of email addresses from the text")
print(f"0. Input text: {text}")

domains_list = re.findall(r'@([a-zA-Z0-9.-]+\.[a-zA-Z]{2,})', text)
print(f"1. List of email address domains: {domains_list}")