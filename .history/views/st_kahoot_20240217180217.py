import streamlit as st
import pandas as pd
import random
from langchain.prompts.chat import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate
from langchain.chains import LLMChain
from langchain_openai import ChatOpenAI

def main():
    
    # Set the OPENAI_API_KEY environment variable
    OPENAI_API_KEY = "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"

    st.write("# 🧠 KAHOOT! Quiz Game")

    # Load dataset
    df = pd.read_pickle("./data/final_recipes_with_cuisine.pkl").to_dict(orient='records')

    template = f"""
    You are a helpful assistant programmed to generate questions based on any text provided. For every chunk of text you receive, you're tasked with designing 5 distinct questions. Each of these questions will be accompanied by 3 possible answers: one correct answer and two incorrect ones. 
    For clarity and ease of processing, structure your response in a way that emulates a Python list of lists. 

    Your output should be shaped as follows:

    1. An outer list that contains 5 inner lists.
    2. Each inner list represents a set of question and answers, and contains exactly 4 strings in this order:
    - The generated question.
    - The correct answer.
    - The first incorrect answer.
    - The second incorrect answer.

    Your output should mirror this structure:
    [
        ["Generated Question 1", "Correct Answer 1", "Incorrect Answer 1.1", "Incorrect Answer 1.2"],
        ["Generated Question 2", "Correct Answer 2", "Incorrect Answer 2.1", "Incorrect Answer 2.2"],
        ...
    ]

    It is crucial that you adhere to this format as it's optimized for further Python processing.

    """

    system_message_prompt = SystemMessagePromptTemplate.from_template(template)
    human_message_prompt = HumanMessagePromptTemplate.from_template("{text}")
    chat_prompt = ChatPromptTemplate.from_messages(
        [system_message_prompt, human_message_prompt]
    )
    
    # Use st.spinner() to block until chain.run(df) is complete
    with st.spinner("Generating quiz data..."):
        
        chain = LLMChain(
            llm=ChatOpenAI(openai_api_key=OPENAI_API_KEY, model="gpt-4-turbo-preview"),
            prompt=chat_prompt,
        )
        quiz_data = chain.run(df)
    print(quiz_data)
    # Once the spinner context exits, the chain.run(df) operation is completed.
    st.write("Quiz data generated successfully!")
    st.write(quiz_data)

    for i in range (100):
        print(quiz_data[i])

    new_quiz_data = []
    # Time to construct the Quiz
    for i in range(5):    

     
        quiz_data_refactored = quiz_data.split("[\"")[i+1]
        quiz_data_refactored = quiz_data_refactored.split("\"]")[0]
        new_quiz_data.append(quiz_data_refactored)

    print(new_quiz_data[0:5])
    # Shuffle the options outside of the loop

    user_answers = []

    for i in range(5):
        question = new_quiz_data[i]
        st.write(f"**Question {i+1}:** {question}")
        answers = []
        for i in range(3):
            if(i==2):
                answer = answer.split(",")[1]
                answers.append(answer)
            elif(i==0):    
                answer = question.split(",")[1]
                answers.append(answer.split(",")[0])
            elif(i==1):    
                answer = answer.split(",")[1]
                answers.append(answer.split(",")[0])
            print(answers)
        user_answer = st.radio(f"Select your answer for Question {i+1}:", options=answers[0:3])
        user_answers.append(user_answer)
    
    # if st.button("Unveil my Score"):
    #     score = 0
    #     incorrect_answers = []
    
    #     for i, question in enumerate(quiz_data):
    #         correct_answer = question[1]
    #         if user_answers[i] == correct_answer:
    #             score += 1
    #         else:
    #             incorrect_answers.append((question[0], correct_answer))
    
    #     if score == len(quiz_data):
    #         st.success(f"Congratulations! You got a perfect score of {score}/{len(quiz_data)}!")
    #         st.balloons()
    #     else:
    #         st.error(f"You scored {score}/{len(quiz_data)}. Here are the incorrect answers:")
    #         for question, correct_answer in incorrect_answers:
    #             st.write(f"Question: {question}, Correct Answer: {correct_answer}")

if __name__ == "__main__":
    main()