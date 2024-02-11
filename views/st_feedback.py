
import streamlit as st

from streamlit_star_rating import st_star_rating

def main():
    st.write("# 🥣 Feedback 🥣")

    stars = st_star_rating("Please rate you experience", maxValue=5, defaultValue=3, key="rating")

if __name__ == "__main__":
    main()