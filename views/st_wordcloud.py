
import streamlit as st
import pandas as pd
import re
from PIL import Image
from data import load_pkl_data
from wordcloud import WordCloud
import matplotlib.pyplot as plt

import nltk
from nltk.tokenize import word_tokenize
from nltk.tag import pos_tag
from nltk.corpus import stopwords

def generate_wordcloud(text):
    wordcloud = WordCloud(width=800, height=800, background_color ='white', min_font_size = 10).generate(text)
    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.tight_layout()
    st.pyplot()

# Tokenize and tag parts of speech for each review
def preprocess_text(text):
    tokens = word_tokenize(text)
    tagged_tokens = pos_tag(tokens)
    return tagged_tokens

# Filter out non-food-related words based on parts of speech
def filter_food_keywords(tagged_tokens):
    food_keywords = []
    for token, tag in tagged_tokens:
        if tag.startswith('NN'):  # Nouns and noun phrases
            food_keywords.append(token.lower())
    return food_keywords

# Main function to extract food-related keywords from text data
def extract_food_keywords(text_data):
    food_keywords_list = []
    for text in text_data:
        tagged_tokens = preprocess_text(text)
        food_keywords = filter_food_keywords(tagged_tokens)
        food_keywords_list.extend(food_keywords)
    return food_keywords_list

def main():
    st.write("# 🥣 RECIPES Dataset 🥣")

    df = load_pkl_data("./data")

    # Text data from 'text' column
    text_data = df['text'].tolist()

    with st.expander("🔎 Dataframe Preview"):
        page_size = 50
        total_rows = df.shape[0]
        num_pages = total_rows // page_size + (1 if total_rows % page_size else 0)
        page_number = st.number_input("Page Number", min_value=1, max_value=num_pages, value=1)
        start_index = (page_number - 1) * page_size
        end_index = min(start_index + page_size, total_rows)
        st.write(df.iloc[start_index:end_index], wide_mode=True)

    st.header('WorldCloud', divider='rainbow')

    tab1, tab2, tab3 = st.tabs(["Word Cloud", "Most Popular Words", "Top food-related keywords"])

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

    with tab3:

        st.write("Via Natural Language Toolkit (NLTK) library, these are the top keywords related to food and dining from the reviews of the dataset:")

        with st.spinner("Generating response..."):
            # Extract food-related keywords
            food_keywords = extract_food_keywords(text_data)

            # Remove stopwords
            stop_words = set(stopwords.words('english'))
            food_keywords = [word for word in food_keywords if word not in stop_words]

            # Display top food-related keywords
            keywords_frequency = nltk.FreqDist(food_keywords)
            top_keywords = keywords_frequency.most_common(20)

            # Convert top_keywords to a pandas DataFrame
            keyword_df = pd.DataFrame(top_keywords, columns=['Keyword', 'Frequency'])

            # Display the table in Streamlit
            st.table(keyword_df)


if __name__ == "__main__":
    main()