
import streamlit as st
import pandas as pd

from streamlit_star_rating import st_star_rating

def main():
    st.write("# 🥣 Feedback 🥣")

    df = pd.read_pickle("./data/recipes.pkl")

    unique_recipe = df["recipe_name"].unique()

    recipe_name = st.selectbox("##### ❓ Select Cuisine type to show the best recipes:", options=[''] + list(unique_recipe) )

    query = st.text_area("##### 🗨️ Place your review: #####", value=recipe_name)

    st.write("##### Place your rating", divider='rainbow')

    stars = st_star_rating("Please rate you experience", maxValue=5, defaultValue=3, key="rating")

    if st.button("Place Review"):
        st.success('Review Placed!', icon='✅')

if __name__ == "__main__":
    main()