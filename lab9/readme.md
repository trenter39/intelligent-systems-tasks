This lab contains seven exercises on text statistics, TF-IDF, and analysis of Shakespeare's *Hamlet*. Run all tasks with `py run_all.py`.

1. Create a bag of unique words.
2. Calculate term frequency (TF).
3. Calculate inverse document frequency (IDF).
4. Calculate TF-IDF values for each sentence.
5. Plot TF-IDF values.
6. Display a word-dispersion plot for selected words in *Hamlet* and count unique tokens.
7. Find hapax legomena, the most common word length, and plot word-length distribution.

Tasks 1–5 are in `task1-5.py`; tasks 6–7 are in `task6-7.py`. The word-length chart is saved as `word_length_distribution.png`.

### Setup

Install the dependencies from this folder:

```
py -m pip install -r requirements.txt
```

NLTK downloads the Gutenberg corpus and tokenizer data quietly when task 6 runs. An internet connection may be required on the first run. The chart tasks open Matplotlib windows; close them to continue.
