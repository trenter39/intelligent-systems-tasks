This lab contains eleven exercises covering regular expressions and English/Ukrainian text processing. Run all tasks with `py run_all.py`, or run one task with `py task1.py` through `py task11.py`.

1. Count words, classify initial letters, locate target words, and replace a word.
2. Extract characters and the first two letters of words, then filter characters.
3. Find programming-language names in text.
4. Extract domains from email addresses.
5. Find numbers containing runs of the digit 5 of the specified lengths.
6. Extract times, dates, hours, and years.
7. Validate Ukrainian postal codes.
8. Tokenize English text and remove punctuation and stop words; tag parts of speech.
9. Count words and stop words, find the longest word, and count four-letter words.
10. Stem and lemmatize English words.
11. Tokenize Ukrainian text, remove stop words and punctuation, and perform stemming and lemmatization.

Tasks 8–10 are grouped in `task8_9_10.py`; task 11 uses `ukrainian_text.txt` and `stop_words_ua.txt`.

### Setup

Install the dependencies from this folder:

```
py -m pip install -r requirements.txt
```

The requirements include the spaCy Ukrainian model. Git must be installed because the Ukrainian stemmer is installed from GitHub. NLTK data is downloaded quietly by the tasks and requires an internet connection if not already present.
