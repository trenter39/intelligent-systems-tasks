import re
from task_logging import print_section

text = (
    "Головне в цьому світі не те, де ми стоїмо, а те, в якому напрямку рухаємося. "
    "Успіх більше не зводиться до перемоги, натомість ви маєте впевнитися, що перемагаєте в правильній грі. "
    "Мистецтво прогресу - це зберігати лад посеред змін і зберігати зміни посеред ладу. "
    "Досвід - це школа, де уроки коштують дорого, але це - єдина школа, де можна навчитися. "
    "Одна з приємних речей, пов'язаних із проблемами, полягає в тому, що багато з них існують лише в нашій уяві. "
)

print_section("Task 1: word count; words starting with a vowel or a consonant; identifying word positions; replacing a word in the text")
print(f"0. Input text: {text}")

word_pattern = r"(?<![\w'])\w+(?:'\w+)*(?![\w'])"
words = re.findall(word_pattern, text)
print(f"1. Word count in the text: {len(words)}")

vowels_pattern = r"(?<![\w'])[УЕЇІАОЄЯИЮуеїіаоєяию]\w*(?:'\w+)*(?![\w'])"
vowel_words = re.findall(vowels_pattern, text)
print(f"2. Words that start with a vowel ({len(vowel_words)} words): {vowel_words}")

consonants_pattern = r"(?<![\w'])[ЦКНГШЩЗХФВПРЛДЖЧСМТБцкнгшщзхфвпрлджчсмтб]\w*(?:'\w+)*(?![\w'])"
consonant_words = re.findall(consonants_pattern, text)
print(f"3. Words that start with a consonant ({len(consonant_words)} words): {consonant_words}")

target_words = ["успіх", "досвід", "зміни"]
print("4. Positions of the target words:")
for word in target_words:
    matches = re.finditer(rf'\b{word}\b', text, re.IGNORECASE)
    positions = [match.start() for match in matches]
    print(f" - '{word}': {positions}")

new_word = "гімназія"
word_to_replace = "школа"
new_text = re.sub(rf"\b{word_to_replace}\b", new_word, text)
print(f"5. Text after replacing the word '{word_to_replace}' with '{new_word}':\n{new_text}")