import streamlit as st
import pandas as pd
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.sentiment import SentimentIntensityAnalyzer


def main():
    st.write("# 🥣 RECIPES Insights 🥣")

    # Load dataset
    df = pd.read_pickle("./data/recipes.pkl")

    # Text data from 'text' column
    text_data = df['text'].tolist()

    # Initialize NLTK sentiment analyzer
    sia = SentimentIntensityAnalyzer()

    # Function to preprocess text
    def preprocess_text(text):
        # Tokenize text
        tokens = word_tokenize(text)
        # Remove stopwords and non-alphanumeric characters
        clean_tokens = [token.lower() for token in tokens if token.isalnum() and token.lower() not in stopwords.words('english')]
        return clean_tokens

    # Define weights for each column (adjust as needed)
    weight_best_score = 0.4
    weight_stars = 0.4
    weight_sentiment = 0.2

    # Calculate overall recipe score
    df['overall_score'] = (df['best_score'] * weight_best_score) + (df['stars'] * weight_stars) + (df['sentiment'] * weight_sentiment)
    
    tab1, tab2, tab3 = st.tabs(["Highly Regarded Recipes", "Areas for improvement", "Top food-related keywords"])

    with tab1: 
        
        st.write("##### 📌 Determine the recipes with the highest overall scores. The overall score for each recipe is calculated by combining the scores from 'best_score', 'stars', and 'sentiment' columns. #####")
        
        # Group by recipe_name and select rows with highest overall score
        highly_regarded_recipes = df.loc[df.groupby('recipe_name')['overall_score'].idxmax()]

        # Sort by overall score in descending order
        highly_regarded_recipes = highly_regarded_recipes.sort_values(by='overall_score', ascending=False)

        # Display highly regarded recipes in a Streamlit table
        st.table(highly_regarded_recipes)

    with tab2:     
        st.markdown('''
            ##### 📌 Proposing points of improvement for recipes involves extracting relevant keywords or phrases from the text that suggest areas for improvement.  
            These could include words like 'improve', 'better', 'missing', 'lacking', etc. 
            We use NLTK's SentimentIntensityAnalyzer to perform sentiment analysis on the text.  
            Based on negative sentiment or presence of improvement keywords, we generate suggestions for improvement.#####        
        ''')            

        with st.spinner("Generating response..."):
            # Analyze points of improvement for recipes with lower scores
            lower_score_recipes = df[df['overall_score'] < df['overall_score'].quantile(0.5)]

            # Function to generate suggestions for improvement
            def generate_suggestions(text_data):
                suggestions = []
                for text in text_data:
                    # Tokenize and preprocess text
                    tokens = preprocess_text(text)
                    # Perform sentiment analysis
                    sentiment_score = sia.polarity_scores(text)['compound']
                    # Identify keywords suggesting improvement
                    improvement_keywords = [token for token in tokens if token in ['improve', 'better', 'missing', 'lacking']]
                    # Generate suggestions based on sentiment and keywords
                    if sentiment_score < 0 or improvement_keywords:
                        suggestions.append({'text': text, 'suggestions': ' '.join(improvement_keywords)})
                return pd.DataFrame(suggestions)
            
            # Generate suggestions for improvement
            improvement_suggestions = generate_suggestions(lower_score_recipes['text'])

            # Exclude rows where 'suggestions' column is null
            improvement_suggestions = improvement_suggestions.dropna(subset=['suggestions'])

            # Add 'recipe_name' column to improvement_suggestions DataFrame
            improvement_suggestions.insert(0, 'recipe_name', lower_score_recipes['recipe_name'].reset_index(drop=True))

            # Display suggestions in a Streamlit table
            st.table(improvement_suggestions)

    with tab3:
        st.write("Recommend new recipes based on analysis (example: selecting top 5 highly regarded recipes)")
        recommended_recipes = highly_regarded_recipes[['recipe_name', 'overall_score']].head(5)

        st.table(recommended_recipes)
