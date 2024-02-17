import pandas as pd

import streamlit as st

from streamlit_star_rating import st_star_rating

def main():
    st.write("# 🕵️ Malicious users")
    st.subheader('❌ Find users that gave malicious ratings', divider='rainbow')
    df = pd.read_pickle("./data/recipes_all.pkl")
    print(df.columns)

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

    df_malicious_users = df.groupby(['user_id', 'user_name'])['user_id'].count().sort_values(ascending=False).reset_index(name='Number of malicious ratings')
    print(df_malicious_users)
    print(df_malicious_users.columns)
    st.table(df_malicious_users)


if __name__ == "__main__":
    main()

