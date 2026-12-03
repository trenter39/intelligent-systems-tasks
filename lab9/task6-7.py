import nltk
from nltk import FreqDist
from nltk.corpus import gutenberg
import matplotlib.pyplot as plt
from pathlib import Path
from task_logging import print_section

nltk.download('gutenberg', quiet=True)
nltk.download('punkt', quiet=True)

print_section("Task 6: creating a dispersion plot of words in the text of Hamlet; determining the number of unique tokens")

hamlet_text = nltk.Text(gutenberg.words('shakespeare-hamlet.txt'))
words_to_track = ['Hamlet', 'Horatio', 'Ghost', 'Polonius']
hamlet_text.dispersion_plot(words_to_track)
print(f"Dispersion plot for {words_to_track} is displayed in a new window")

unique_tokens = sorted(set(hamlet_text))
print(f"Number of unique tokens: {len(unique_tokens)}")

print_section("Task 7: determining words that occur once; determining the most common word length; creating a chart of the distribution of word lengths")

hapaxes = hamlet_text.vocab().hapaxes()
print(f"First 100 words that occur once: {hapaxes[:100]}")

words_only = [word for word in hamlet_text if word.isalpha()]
word_lengths = [len(w) for w in words_only]
fdist_lengths = FreqDist(word_lengths)

most_common_len = fdist_lengths.max()
print(f"Most common word length: {most_common_len}")

print(f"Chart of the distribution of word lengths is displayed in a new window\n")
plt.figure(figsize=(10, 5))
fdist_lengths.plot(title="Distribution of word lengths in Hamlet")
output_path = Path(__file__).resolve().parent / "word_length_distribution.png"
plt.savefig(output_path)
plt.show()