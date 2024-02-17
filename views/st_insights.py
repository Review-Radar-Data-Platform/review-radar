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
    df = pd.read_pickle("./data/final_dataset.pkl")

    # Group by meal type and cuisine
    df_group = df.groupby(['recipe_name', "meal_type", "cuisine_type"])['sentiment'].mean().reset_index()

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
    
    t_highlyregarded, t_bestmealtype, t_cuisinetype, t_toprecipes, t_foodcategories, t_malicious, t_popularity, t_improvements = st.tabs(["Highly Regarded Recipes", "Top 10 recipes by meal type", "Top 10 recipes by cuisine type",
                                "Top Recipes", "Top Recipe categories", "Malicious Reviewers", "Popularity Over Time", "Areas for improvement" ])

    with t_highlyregarded:
        
        st.write("##### 📌 Determine the recipes with the highest overall scores. The overall score is calculated by combining the scores from 'best_score', 'stars', and 'sentiment' columns. #####")
        
        # Group by recipe_name and select rows with highest overall score
        highly_regarded_recipes = df.loc[df.groupby('recipe_name')['overall_score'].idxmax()]

        # Sort by overall score in descending order
        highly_regarded_recipes = highly_regarded_recipes.sort_values(by='overall_score', ascending=False)

        # Display highly regarded recipes in a Streamlit table
        st.table(highly_regarded_recipes)

    with t_bestmealtype:

        unique_values_cuisine_type = df["meal_type"].unique()
        selected_meal_type = st.selectbox("##### ❓ Select Meal type to analyze:", options=[''] + list(unique_values_cuisine_type))

        with st.spinner("Generating response..."):
            st.dataframe(df_group[df_group["meal_type"] == selected_meal_type].sort_values(by='sentiment', ascending=False).reset_index(drop=True), use_container_width=True)
            df_group.index = df_group.index + 1

    with t_cuisinetype:

        unique_values_cuisine_type = df["cuisine_type"].unique()

        selected_cuisine_type = st.selectbox("##### ❓ Select Cuisine type to show the best recipes:", options=[''] + list(unique_values_cuisine_type) )
        
        if not selected_cuisine_type:
            st.warning("Please select a Cuisine type from dropdown.")
        else:
            st.dataframe(df_group[df_group["cuisine_type"] == selected_cuisine_type].sort_values(by='sentiment', ascending=False).reset_index(drop=True), use_container_width=True)
            df_group.index = df_group.index + 1

    with t_toprecipes:
        st.write("##### 📌 Top 10 recipes #####")
        st.dataframe(df_group.sort_values(by='sentiment', ascending=False).reset_index(drop=True), use_container_width=True)
        df_group.index = df_group.index + 1

    with t_foodcategories:

        food_category = st.selectbox("##### ❓ Select Recipe Category to analyze:", options=["", "Meal type", "Cuisine type"])

        if not food_category:
            st.warning("Please select a recipe Category to analyze.")
        else:
            with st.spinner("Generating response..."):
                if food_category == "Meal type":
                    cat = "meal_type"
                else:
                    cat = "cuisine_type"
                category_scores = df.groupby(cat)['sentiment'].mean().reset_index()
                st.dataframe(category_scores.sort_values(by='sentiment', ascending=False).reset_index(drop=True), use_container_width=True)
                category_scores.index = category_scores.index + 1

    with t_malicious:
        st.write("### 🕵️ Malicious Reviewers")
        st.write('##### 📌 Reviewers that have placed favorable or non favorable reviews (based on sentiment analysis), however the thumbs Up / Thumbs Down Rating has a high discrepancy #####', divider='rainbow')

        percentage = 1.25
        df_non_useful = df[df['thumbs_down'] > df["thumbs_up"] * percentage]
        print(df_non_useful)
        print(df_non_useful[df_non_useful["Unnamed: 0"] == 23])

        # Define the limit for the difference
        threshold = 3
        df = df[df['stars'] != 0]
        # Create a boolean mask to filter rows where the difference exceeds the limit
        discrepancy_rows = abs(df['stars'] - df['sentiment']) > threshold

        # Retrieve the rows where the difference exceeds the limit
        df_inconsistency = df[discrepancy_rows]
        print(df_inconsistency)
        combined_df = pd.concat([df_non_useful, df_inconsistency], ignore_index=True)
        combined_df.drop_duplicates(inplace=True)
        print(combined_df)

        df_malicious_users = df.groupby(['user_id', 'user_name'])['user_id'].count().sort_values(
            ascending=False).reset_index(name='Number of malicious ratings')
        print(df_malicious_users)
        print(df_malicious_users.columns)
        st.dataframe(df_malicious_users, use_container_width=True)

    with t_popularity:

        st.write("##### 📌 Track the Popularity of a Recipe Over Time, based on best_score values #####")

        # Extract unique recipe names
        unique_recipe_names = df['recipe_name'].unique()

        # Sidebar to select sample questions
        selected_dish = st.selectbox("##### ❓ Select a recipe to analyze:", options=[''] + list(unique_recipe_names))

        with st.spinner("Generating response..."):
            # Filter rows
            recipe_df = df[df['recipe_name'] == selected_dish][['created_at', 'best_score']]

            # Convert created_at to datetime if it's not already
            recipe_df['created_at'] = pd.to_datetime(recipe_df['created_at'], unit='s')

            # Set created_at as the index
            recipe_df.set_index('created_at', inplace=True)

            # Plotting
            st.set_option('deprecation.showPyplotGlobalUse', False)
            plt.figure(figsize=(10, 6))
            recipe_df.plot(color='skyblue')
            plt.xlabel('Time')
            plt.ylabel('Best Score')
            plt.title(f'{selected_dish} Recipe Ratings Over Time')  # Dynamic title based on selected recipe
            plt.xticks(rotation=45)  # Rotate x-axis labels for better readability
            plt.tight_layout()  # Adjust layout to prevent clipping of labels
            st.pyplot()  # Display the plot in Streamlit

    with t_improvements:
        st.markdown('''
            ##### 📌 Proposing points of improvement for recipes involves extracting relevant keywords or phrases from the text that suggest areas for improvement.  #####
            ##### These could include words like 'improve', 'better', 'missing', 'lacking', etc. NLTK's SentimentIntensityAnalyzer is used to perform sentiment analysis on the text.  #####
            ##### Based on negative sentiment or presence of improvement keywords, suggestions for improvement are generated.  #####      
        ''')

        with st.spinner("Generating response..."):
            # Analyze points of improvement for recipes with lower scores
            lower_score_recipes = df[df['overall_score'] < df['overall_score'].quantile(0.5)]

            # Text data from 'text' column
            text_data = df['text'].tolist()

            # Function to generate suggestions for improvement
            def generate_suggestions(text_data):
                suggestions = []
                for text in text_data:
                    # Tokenize and preprocess text
                    tokens = preprocess_text(text)
                    # Perform sentiment analysis
                    sentiment_score = sia.polarity_scores(text)['compound']
                    # Identify keywords suggesting improvement
                    improvement_keywords = [token for token in tokens if
                                            token in ['improve', 'better', 'missing', 'lacking']]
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


if __name__ == "__main__":
    main()