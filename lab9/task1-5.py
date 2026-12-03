import math
import matplotlib.pyplot as plt
from task_logging import print_section

sentences = [
    "Дані є основою для навчання сучасних систем.",
    "Сучасні інтелектуальні системи використовуються великі дані для аналізу та прогнозування.",
    "Алгоритми машинного навчання обробляють ці дані надзвичайно швидко.",
    "Якісні дані та складні системи забезпечують точність роботи алгоритмів у реальному часі."
]

print_section("Task 1: creating a list of unique words ('bag of words')")
print(f"Input text: {' '.join(sentences)}")

bag_of_words = set()
for s in sentences:
    for word in s.lower().split():
        bag_of_words.add(word)

unique_words = sorted(list(bag_of_words))
print(f"List of unique words: {unique_words}")

print_section("Task 2: calculating Term Frequency (TF) - the frequency of terms")

def compute_tf(sentence):
    words = sentence.lower().split()
    tf_dict = {}
    for word in words:
        tf_dict[word] = tf_dict.get(word, 0) + 1
    for word in tf_dict:
        tf_dict[word] = tf_dict[word] / len(words)
    return tf_dict

tfs = [compute_tf(s) for s in sentences]
print(f"Values of term frequency (TF): {tfs}")

print_section("Task 3: calculating Inverse Document Frequency (IDF) - the inverse frequency of documents")

def compute_idf(sentences):
    n = len(sentences)
    idf_dict = {}
    for word in unique_words:
        count = sum(1 for s in sentences if word in s.lower().split())
        idf_dict[word] = math.log(n / count) if count > 0 else 0
    return idf_dict

idfs = compute_idf(sentences)
print(f"Values of inverse document frequency (IDF): {idfs}")

print_section("Task 4: calculating TF-IDF - a statistical measure of the importance of a word in a document")

tf_idfs = []
for tf in tfs:
    tfidf_sentence = {word: val * idfs.get(word, 0) for word, val in tf.items()}
    tf_idfs.append(tfidf_sentence)

for i, tf_idf in enumerate(tf_idfs, 1):
    print(f"TF-IDF for sentence {i}: {tf_idf}")

print_section("Task 5: creating a chart of the statistical measure of the importance of words in a document")
print("The chart is displayed in a new window")

fig, axes  = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('TF-IDF values for each sentence', fontsize=16)

axes_flat = axes.flatten()

for i in range(len(tf_idfs)):
    ax = axes_flat[i]
    data = tf_idfs[i]

    ax.bar(data.keys(), data.values(), color='skyblue', edgecolor='navy')

    ax.set_title(f"Sentence #{i + 1}")
    ax.tick_params(axis='x', rotation=45)
    ax.set_ylabel("Importance (TF-IDF)")

plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.show()