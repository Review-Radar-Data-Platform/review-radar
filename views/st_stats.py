import os

import pandas as pd
import streamlit as st


def main():
    # Set the OPENAI_API_KEY environment variable

    st.write("# 📊Insights")
    st.subheader('💡 Valuable insights from recipes', divider='rainbow')


    df = pd.read_pickle("./data/final_dataset.pkl")
    print(df.columns)
    df_group = df.groupby(['recipe_name', "meal_type", "cuisine_type"])['sentiment'].mean().reset_index()
    print(df_group.columns)

    tab1, tab2, tab3, tab4 = st.tabs(["Top 10 recipes by meal type", "Top 10 recipes by cuisine type",
                                "Top 10 recipes", "Top Food categories"])

    with tab1:
        st.write("##### 📌 Top 10 recipes based on meal type. #####")
        unique_values_cuisine_type = df["meal_type"].unique()
        selected_meal_type = st.selectbox("##### ❓ Meal type:", options=unique_values_cuisine_type)
        st.table(df_group[df_group["meal_type"] == selected_meal_type].sort_values(by='sentiment', ascending=False).
                 head(10).reset_index(drop=True))
        df_group.index = df_group.index + 1

    with tab2:
        st.write("##### 📌 Top 10 recipes based on cuisine type. #####")
        unique_values_cuisine_type = df["cuisine_type"].unique()
        selected_cuisine_type = st.selectbox("##### ❓ Cuisine type:", options=unique_values_cuisine_type)
        st.table(df_group[df_group["cuisine_type"] == selected_cuisine_type].sort_values(by='sentiment',
                                                                                   ascending=False).head(10).reset_index(
            drop=True))
        df_group.index = df_group.index + 1
    with tab3:
        st.write("##### 📌 Top 10 recipes #####")
        st.table(df_group.sort_values(by='sentiment', ascending=False).head(10).reset_index(drop=True))
        df_group.index = df_group.index + 1
    with tab4:
        st.write("##### 📌 Top Food categories #####")
        food_category = st.selectbox("##### ❓ Category :", options=["Meal type", "Cuisine type"])
        if food_category == "Meal type":
            cat = "meal_type"
        else:
            cat = "cuisine_type"
        category_scores = df.groupby(cat)['sentiment'].mean().reset_index()
        st.table(category_scores.sort_values(by='sentiment', ascending=False).reset_index(drop=True))
        category_scores.index = category_scores.index + 1
if __name__ == "__main__":
    main()
