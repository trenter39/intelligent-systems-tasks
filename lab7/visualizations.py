import matplotlib.pyplot as plt
from wordcloud import WordCloud

def show_wordcloud(text_data):
    wordcloud = WordCloud(width=800, height=400, background_color='white', colormap='viridis').generate(text_data)

    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.title('Word cloud from reviews', fontsize=16)
    plt.tight_layout()
    plt.show()