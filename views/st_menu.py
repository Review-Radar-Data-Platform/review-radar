import string

import pandas as pd
import streamlit as st
import numpy as np
from datetime import datetime

from langchain_openai import OpenAI
from pandasai import SmartDataframe


def main():
    #Final dataset contains all
    df = pd.read_pickle("./data/final_dataset.pkl")
    st.write("# 🍽️Personalized menu")
    st.subheader('📋Create your own personalised menu', divider='rainbow')

    unique_values_diet_type = df["diet_type"].unique()
    selected_diet_type = st.selectbox("##### ❓ Type of diet :", options=unique_values_diet_type)

    unique_values_cuisine_type = df["cuisine_type"].unique()
    all_cuisine_types = np.append(unique_values_cuisine_type, "All")
    selected_cuisine_type = st.selectbox("##### ❓ Cuisine type:", options=all_cuisine_types)

    allergies = st.text_area("##### 🗨️ Write your allergies or food ingredients that you want to avoid: #####")

    # Convert created_at to datetime if it's not already
    df['created_at'] = pd.to_datetime(df['created_at'], unit='s')
    df['created_at'] = df['created_at'].dt.month

    # Get the current datetime
    current_month_number = datetime.now().month
    print(current_month_number)
    filtered_df = df[(df['created_at'] == current_month_number) & (df['diet_type'] == selected_diet_type)]
    if (selected_cuisine_type != "All"):
        print("After cuisine")
        filtered_df = filtered_df[filtered_df['cuisine_type'] == selected_cuisine_type]
        print(filtered_df)

    # Create a translation table to remove punctuation
    translator = str.maketrans('', '', string.punctuation)
    # Remove punctuation from the sentence
    allergies = allergies.translate(translator)
    allergies_words = allergies.split()

    if st.button("Generate"):
        if allergies:
            filtered_df = filtered_df[~filtered_df['common_ingredients'].isin(allergies_words)]

        # Grouping is applied now because the same recipe may contain different ingredients
        # Only filtered rows must be included

        df_grouped = filtered_df.groupby(['recipe_name', 'meal_type'])['sentiment'].mean().reset_index()

        # Use groupby on 'meal_type' and find the index of the max rating within each group
        idx = df_grouped.groupby('meal_type')['sentiment'].idxmax()
        # Use the indices to filter the original DataFrame
        best_recipes = df_grouped.loc[idx]

        st.write("##### 📋 Suggested Menu based on your preferences: #####")
        st.table(best_recipes)
        print(best_recipes)

if __name__ == "__main__":
    main()


