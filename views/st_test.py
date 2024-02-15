import os

import pandas as pd
import streamlit as st


def main():
    # Set the OPENAI_API_KEY environment variable
    os.environ["OPENAI_API_KEY"] = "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"

    st.write("# Ask PandasAI")

    df = pd.read_csv("./data/final_recipes_with_cuisine.pkl")

    recipe_dishes = df['recipe_name']

    # Sidebar to select sample questions
    selected_dish = st.selectbox("##### ❓ Select a dish to generate:", options=recipe_dishes)
