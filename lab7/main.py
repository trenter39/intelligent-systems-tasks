import pandas as pd
from collections import Counter
from pathlib import Path
import text_processing as tp
import visualizations as vz


def print_section(title):
    separator = "=" * 60
    print(f"{separator}\n{title}\n{separator}")


def main():
    # Load reviews
    reviews_path = Path(__file__).resolve().parent / "reviews.json"
    df = pd.read_json(reviews_path)

    # Process text and sentiment analyze
    df['cleaned_review'] = df['review_text'].apply(tp.clean_text)
    df['sentiment'] = df['review_text'].apply(tp.get_sentiment)

    print_section("Task 1: Text cleaning")
    print("Clean text example")
    print(f"Original: {df['review_text'].iloc[0]}")
    print(f"Cleaned:  {df['cleaned_review'].iloc[0]}")

    # Analyze word occurences
    all_text = " ".join(df['cleaned_review'])
    word_counts = Counter(all_text.split())

    print_section("Task 2: Word frequency analysis")
    print("Top 10 popular words")
    for word, count in word_counts.most_common(10):
        print(f"{word}: {count}")

    print_section("Task 3: Sentiment analysis")
    print(df[['review_text', 'rating', 'sentiment']].head(10))

    # Correlation analysis
    correlation = df['rating'].corr(df['sentiment'])
    print_section("Task 4: Rating / Sentiment correlation analysis")
    print(f"Correlation between rating and sentiment analysis: {correlation:.2f}")

    if correlation > 0.5:
        print("Summary: There is a strong direct connection. A well-designed algorithm of user emotions!")
    else:
        print("Summary: Connection is weak or missing.")

    # Visualization
    print_section("Task 5: Visualization")
    print("Displayed the word cloud of the most popular words in the reviews")
    vz.show_wordcloud(all_text)

if __name__ == "__main__":
    main()