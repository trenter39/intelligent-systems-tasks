import nltk, spacy, string
from pathlib import Path
from nltk.tokenize import word_tokenize
from task_logging import print_section
from uk_stemmer import UkStemmer

nltk.download('punkt', quiet=True)

lab_directory = Path(__file__).resolve().parent
text_filename = lab_directory / "ukrainian_text.txt"
stopwords_filename = lab_directory / "stop_words_ua.txt"

with open(text_filename, "r", encoding="utf-8") as f:
    raw_text = f.read()
with open(stopwords_filename, "r", encoding="utf-8") as f:
    raw_stopwords = f.read().replace(',', ' ')
    stop_words_ua = set(word.strip().lower() for word in raw_stopwords.split() if word.strip())

print_section("Task 11: tokenization, removal of stop words and punctuation, obtaining statistics about the text, and performing stemming and lemmatization of the Ukrainian text")
print(f"0. Input text: {raw_text}")

all_tokens = word_tokenize(raw_text)
punct_count = sum(1 for token in all_tokens if token in string.punctuation)
words_only = [word for word in all_tokens if word not in string.punctuation]
found_stopwords_count = sum(1 for word in words_only if word.lower() in stop_words_ua)
clean_words = [word for word in words_only if word.lower() not in stop_words_ua]

print(f"1. Volume of the input text (characters): {len(raw_text)}")
print(f"2. Total number of tokens: {len(all_tokens)}")
print(f"3. Number of punctuation marks: {punct_count}")
print(f"4. Number of stop words in the text: {found_stopwords_count}")
print(f"5. Number of words in the output text (without punctuation and stop words): {len(clean_words)}")

uk_stemmer = UkStemmer()

nlp = spacy.load("uk_core_news_sm")
doc = nlp(" ".join(clean_words))

print("6. Performing stemming and lemmatization operations:")
print(f"{'Original word':<18} | {'Stemming':<15} | {'Lemmatization'}")
print("-" * 60)

for token in doc[:30]:
    word = token.text
    stemmed = uk_stemmer.stem_word(word.lower())
    lemma = token.lemma_

    print(f"{word:<18} | {stemmed:<15} | {lemma}")