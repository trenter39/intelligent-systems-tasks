import nltk
from task_logging import print_section
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)
nltk.download('averaged_perceptron_tagger_eng', quiet=True)

text = (
    "The ancient forest woke up as the first rays of sunlight pierced through the dense canopy. "
    "Birds began their morning songs, filling the crisp air with joyful melodies. "
    "A gentle breeze rustled the leaves, creating a soothing whisper that echoed across the valley. "
    "Near the crystal-clear stream, a young deer carefully drank the cold water. "
    "Colorful butterflies danced around the blooming wildflowers scattered across the meadow. "
    "Tall pine trees stood like silent guardians over the peaceful landscape. "
    "Beneath the soil, a complex network of roots connected the entire ecosystem. "
    "A curious squirrel scurried up a massive oak tree, clutching a newly found acorn. "
    "As the day progressed, the temperature rose, warming the damp earth. "
    "Nature always finds a perfect balance in these untouched wilderness areas. "
)

print_section("Task 8: performing tokenization by sentences and words; removing punctuation and stop words; determining the parts of speech of the words")
print(f"0. Input text: {text}")

sentences = sent_tokenize(text)
print(f"\n1. Tokenization by sentences (Number of sentences: {len(sentences)}):")
for i, sentence in enumerate(sentences, 1):
    print(f"\\{i}. {sentence}")

words = word_tokenize(text)
print(f"\n2. Tokenization by words (Total number of tokens: {len(words)}): \n{words}")

words_no_punct = [word for word in words if word.isalnum()]
print(f"\n3. Words without punctuation (total: {len(words_no_punct)}): \n{words_no_punct}")

stop_words = set(stopwords.words('english'))
filtered_words = [word for word in words_no_punct if word.lower() not in stop_words]
print(f"\n4. Words without stop words (total: {len(filtered_words)}): \n{filtered_words}")

pos_tags = nltk.pos_tag(filtered_words)
print("\n5. Parts of speech for the filtered words:")
for word, tag in pos_tags:
    print(f"{word:15} -> {tag}")

print_section("Task 9: counting the number of words in each sentence; determining the number of stop words, the longest word, and the number of words containing 4 characters.")

print("1. Counting the number of words in each sentence:")
for i, sentence in enumerate(sentences, 1):
    sentence_words = word_tokenize(sentence)
    sent_clean_words = [word for word in sentence_words if word.isalnum()]
    print(f"Sentence {i}: {len(sent_clean_words)} words")

found_stop_words = [word for word in words_no_punct if word.lower() in stop_words]
print(f"2. Number of stop words in the text: {len(found_stop_words)}")

longest_word = max(words_no_punct, key=len)
print(f"3. The longest word: '{longest_word}' (length: {len(longest_word)} characters)")

four_char_words = [word for word in words_no_punct if len(word) == 4]
print(f"4. Number of words with 4 characters: {len(four_char_words)}")
print(f"4-character words: {list(set(four_char_words))}")

print_section("Task 10: performing stemming and lemmatization operations")

stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

print(f"{'Original word':<18} | {'Stemming':<18} | {'Lemmatization'}")
print("-" * 60)
for word in filtered_words[:30]:
    stemmed_word = stemmer.stem(word)
    lemmatized_word = lemmatizer.lemmatize(word.lower())
    print(f"{word:<18} | {stemmed_word:<18} | {lemmatized_word}")