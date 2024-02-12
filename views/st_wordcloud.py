
import streamlit as st

from PIL import Image
from data import load_pkl_data

def main():
    st.write("# 🥣 RECIPES Dataset 🥣")

    df = load_pkl_data("./data")

    with st.expander("🔎 Dataframe Preview"):
        st.write(df.tail(10))

    st.header('WorldCloud', divider='rainbow')

    #opening the image
    image = Image.open('./images/wrdcloud.jpg')
    new_image = image.resize((1100, 800))

    #displaying the image on streamlit app
    st.image(new_image, caption='most popular words from dataset')

if __name__ == "__main__":
    main()