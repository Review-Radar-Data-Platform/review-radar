import streamlit as st
from streamlit_tags import st_tags
import pandas as pd

def main():

    df = pd.read_pickle("./data/recipes_all.pkl")

    # Function to filter DataFrame based on tags
    def filter_dataframe_by_tags(tags):
        # Initialize an empty DataFrame to store filtered rows
        filtered_df = df.copy()
        for tag in tags:
            # Filter DataFrame to rows containing the tag in 'text' column
            filtered_df = filtered_df[filtered_df['text'].str.contains(tag, case=False)]
        return filtered_df

    maxtags = 10

    keywords = st_tags(
        label='# Search Reviews:',
        text='Press enter to add more',
        value=['recipe'],
        suggestions=[],
        maxtags=maxtags,
        key="aljnf")

    filtered_df = filter_dataframe_by_tags(keywords)

    st.write("### 💡 Reviews matching all tags from keywords:")
    
    if filtered_df.empty:
        st.write("No recipes found matching the search criteria.")
    else:
        st.write(filtered_df)

if __name__ == "__main__":
    main()      