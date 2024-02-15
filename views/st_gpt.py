# Example questions:
# How popular does the recipe "Creamy White Chili" appear to be?
# what is the average sentiment for the "Creamy White Chili" recipe?
# What Recipe Modifications do users suggest for "Creamy White Chili"?
# Place in a table the recipes with the best reviews
# Plot a bar chart with the ten best recipes based on reviews 
# Plot a pie chart with the 10 recipes with the best score

import os

import streamlit as st
from pandasai import SmartDataframe
from pandasai.callbacks import BaseCallback
from pandasai.llm import OpenAI
from pandasai.responses.response_parser import ResponseParser

from data import load_pkl_data
#from data import load_csv_file

class StreamlitCallback(BaseCallback):
    def __init__(self, container) -> None:
        """Initialize callback handler."""
        self.container = container

    def on_code(self, response: str):
        self.container.code(response)


class StreamlitResponse(ResponseParser):
    def __init__(self, context) -> None:
        super().__init__(context)

    def format_dataframe(self, result):
        st.dataframe(result["value"])
        return

    def format_plot(self, result):
        st.image("./temp_chart.png")
        # st.image(result["value"])
        return

    def format_other(self, result):
        st.write(result["value"])
        return

def main():
    
    # Set the OPENAI_API_KEY environment variable
    os.environ["OPENAI_API_KEY"] = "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"

    st.write("# Ask PandasAI")

    df = load_pkl_data("./data")
    #df = load_csv_data("./data3") #slower

    # Display the DataFrame with pagination
    with st.expander("🔎 Dataframe Preview"):
        page_size = 50
        total_rows = df.shape[0]
        num_pages = total_rows // page_size + (1 if total_rows % page_size else 0)
        page_number = st.number_input("Page Number", min_value=1, max_value=num_pages, value=1)
        start_index = (page_number - 1) * page_size
        end_index = min(start_index + page_size, total_rows)
        st.write(df.iloc[start_index:end_index])

    # Sample questions
    sample_questions = [
        "How popular does the recipe 'Creamy White Chili' appear to be?",
        "What is the average sentiment for the 'Creamy White Chili' recipe?",
        "What Recipe Modifications do users suggest for 'Creamy White Chili'?",
        "Place in a table the recipes with the best reviews",
        "Plot a bar chart with the ten best recipes based on reviews",
        "Plot a pie chart with the 10 recipes with the best score"
    ]

    # Sidebar to select sample questions
    selected_question = st.selectbox("##### ❓ Select a sample question:", options=sample_questions)        

    query = st.text_area("##### 🗨️ Chat with Dataframe: #####", value=selected_question)

    if st.button("Generate"):
        if query:
            with st.spinner("Generating response..."):
                llm = OpenAI(api_token=os.environ["OPENAI_API_KEY"])
                query_engine = SmartDataframe(
                    df,
                    config={
                        "llm": llm,
                        "response_parser": StreamlitResponse
                    },
                )
                answer = query_engine.chat(query)
         

if __name__ == "__main__":
    main()