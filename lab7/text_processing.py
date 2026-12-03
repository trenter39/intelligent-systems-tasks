import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import string
from textblob import TextBlob

nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)
nltk.download('stopwords', quiet=True)

stop_words = set(stopwords.words('english'))

def clean_text(text):
    text = str(text).lower()
    tokens = word_tokenize(text)
    cleaned_tokens = [
        word for word in tokens
        if word not in stop_words and word not in string.punctuation
    ]
    return " ".join(cleaned_tokens)

def get_sentiment(text):
    blob = TextBlob(str(text))
    return blob.sentiment.polarity