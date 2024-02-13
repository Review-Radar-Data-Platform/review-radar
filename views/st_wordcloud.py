
import streamlit as st
import pandas as pd
import re
from PIL import Image
from data import load_pkl_data
from wordcloud import WordCloud
import matplotlib.pyplot as plt

def generate_wordcloud(text):
    wordcloud = WordCloud(width=800, height=800, background_color ='white', min_font_size = 10).generate(text)
    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.tight_layout()
    st.pyplot()

def main():
    st.write("# 🥣 RECIPES Dataset 🥣")

    df = load_pkl_data("./data")

    with st.expander("🔎 Dataframe Preview"):
        page_size = 50
        total_rows = df.shape[0]
        num_pages = total_rows // page_size + (1 if total_rows % page_size else 0)
        page_number = st.number_input("Page Number", min_value=1, max_value=num_pages, value=1)
        start_index = (page_number - 1) * page_size
        end_index = min(start_index + page_size, total_rows)
        st.write(df.iloc[start_index:end_index], wide_mode=True)

    st.header('WorldCloud', divider='rainbow')

    tab1, tab2 = st.tabs(["Word Cloud", "Most Popular Words"])

    with tab1:        
        # Hide deprecation message
        st.set_option('deprecation.showPyplotGlobalUse', False)
        # Generating word cloud from 'text' column
        generate_wordcloud(df['text'].str.cat(sep=' '))

    with tab2:
        # Filtering text to include only food-related words
        food_words = ["food", "recipe", "cook", "ingredient","time", "family", "chicken", "cake", "bread", "cheese", "cream", "sugar", "soup", "sauce", "flour", "chocolate", "banana", "fresh", "butter"]
        text = ' '.join(re.findall(r'\b(?:%s)\b' % '|'.join(food_words), df['text'].str.lower().str.cat(sep=' ')))
        word_counts = pd.Series(text.split()).value_counts().reset_index()
        word_counts.columns = ['Word', 'Occurrences']
        st.table(word_counts)

if __name__ == "__main__":
    main()