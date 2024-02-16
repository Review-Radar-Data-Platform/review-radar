import streamlit as st
import pandas as pd
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.sentiment import SentimentIntensityAnalyzer
import matplotlib.pyplot as plt
from datetime import datetime

def main():
    nltk.download('vader_lexicon')
    nltk.download('punkt')
    nltk.download('stopwords')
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
    
    tab1, tab2, tab3 = st.tabs(["Highly Regarded Recipes", "Areas for improvement", "Popularity Over Time"])

    with tab1: 
        
        st.write("##### 📌 Determine the recipes with the highest overall scores. The overall score is calculated by combining the scores from 'best_score', 'stars', and 'sentiment' columns. #####")
        
        # Group by recipe_name and select rows with highest overall score
        highly_regarded_recipes = df.loc[df.groupby('recipe_name')['overall_score'].idxmax()]

        # Sort by overall score in descending order
        highly_regarded_recipes = highly_regarded_recipes.sort_values(by='overall_score', ascending=False)

        # Display highly regarded recipes in a Streamlit table
        st.table(highly_regarded_recipes)

    with tab2:     
        st.markdown('''
            ##### 📌 Proposing points of improvement for recipes involves extracting relevant keywords or phrases from the text that suggest areas for improvement.  #####
            ##### These could include words like 'improve', 'better', 'missing', 'lacking', etc. NLTK's SentimentIntensityAnalyzer is used to perform sentiment analysis on the text.  #####
            ##### Based on negative sentiment or presence of improvement keywords, suggestions for improvement are generated.  #####      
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

            # Add 'recipe_name' column to improvement_suggestions DataFrame
            improvement_suggestions.insert(0, 'recipe_name', lower_score_recipes['recipe_name'].reset_index(drop=True))

            # Apply strip() method to remove leading and trailing whitespace from each element in 'suggestions' column
            improvement_suggestions['suggestions'] = improvement_suggestions['suggestions'].str.strip()

            # Exclude rows where 'suggestions' column is empty after stripping whitespace
            improvement_suggestions = improvement_suggestions[improvement_suggestions['suggestions'] != '']

            # Display suggestions in a Streamlit table
            st.table(improvement_suggestions)

    with tab3:
        st.write("##### 📌 Track the Popularity of Recipes Over Time #####")

        # Check if 'created_at' column exists
        if 'created_at' not in df.columns:
            st.error(
                "The 'created_at' column is not found in the DataFrame. Please make sure it exists before proceeding.")
            return  # Stop the function if the 'created_at' column does not exist

        # Convert Unix epoch timestamps to datetime objects
        df['created_at'] = pd.to_datetime(df['created_at'], unit='s')

        # Select a recipe to view its popularity trend
        recipe_names = df['recipe_name'].unique()
        selected_recipe = st.selectbox('Select a Recipe', recipe_names)

        # Filter data for the selected recipe
        recipe_data = df[df['recipe_name'] == selected_recipe]

        # Group data by month and year, then count the number of occurrences
        recipe_data['month_year'] = recipe_data['created_at'].dt.to_period('M')
        popularity_trend = recipe_data.groupby('month_year').size().reset_index(name='popularity')

        # Plotting the popularity trend
        fig, ax = plt.subplots()
        ax.plot(popularity_trend['month_year'].astype(str), popularity_trend['popularity'], marker='o')
        ax.set_xlabel('Month-Year')
        ax.set_ylabel('Popularity Count')
        ax.set_title(f'Popularity Trend for {selected_recipe}')
        ax.tick_params(axis='x', rotation=45)
        st.pyplot(fig)

if __name__ == "__main__":
    main()