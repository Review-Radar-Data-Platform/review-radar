import os

import pandas as pd
import streamlit as st
import requests
from openai import OpenAI


def main():

    # Set the OPENAI_API_KEY environment variable
    client = OpenAI(api_key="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")

    st.write("# 🖼️ Image Generation")
    st.subheader('💭 Let AI imagine how a dish looks like', divider='rainbow')

    df = pd.read_pickle("./data/final_recipes_with_cuisine.pkl")

    recipe_dishes = df['recipe_name']

    # Sidebar to select sample questions
    selected_dish = st.selectbox("##### ❓ Select a dish to generate:", options=recipe_dishes)

    if st.button("Generate"):

        with st.spinner("Generating image..."):
            # Generate
            response = client.images.generate(
                model="dall-e-2",
                prompt=selected_dish,
                size="256x256",
                quality="standard",
                n=1,
            )

            response2 = str(response) + "end"

            path1 = response2.split("url='")[1]
            image_url = path1.split("')])end")[0]

            print(image_url)
            
            # Fetch image data
            img_data = requests.get(image_url).content

            # Display the image in Streamlit
            st.image(img_data, caption=selected_dish, width=1000)

