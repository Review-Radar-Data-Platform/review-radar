import streamlit as st
import random

def main():

    st.write("# 🧠 KAHOOT! Quiz Game")
    st.subheader('💭 Guess the cuisine for these dishes', divider='rainbow')

    quiz_data = [
        ["What cuisine type is the 'Cheeseburger Soup' recipe categorized under?", "American", "Mexican", "Italian"],
        ["Which cuisine type does the 'Enchilada Casser-Ole!' recipe belong to?", "Mexican", "American", "Italian"],
        ["Under which cuisine type is the 'Zucchini Pizza Casserole' classified?", "Italian", "American", "Mexican"],
        ["How is the 'Teriyaki Chicken Thighs' recipe classified in terms of cuisine type?", "Japanese", "Chinese", "Mexican"],
        ["What type of cuisine is associated with the 'Chicken And Dumplings' recipe?", "Chinese", "American", "Italian"]
    ]

    print(quiz_data)  

    user_answers = []

    for i, question in enumerate(quiz_data):
        st.write(f"**Question {i+1}:** {question[0]}")
        # Shuffle the options while keeping the correct answer at index 0
        options = question[1:]
        random.shuffle(options)
        user_answer = st.radio(f"Select your answer for Question {i+1}:", options=options, key=f"question_{i}")
        user_answers.append(user_answer)

    if st.button("Unveil my Score"):
        score = 0
        incorrect_answers = []

        for i, question in enumerate(quiz_data):
            correct_answer = question[1]
            if user_answers[i] == correct_answer:
                score += 1
            else:
                incorrect_answers.append((question[0], correct_answer))

        if score == len(quiz_data):
            st.success(f"Congratulations! You got a perfect score of {score}/{len(quiz_data)}!")
            st.balloons()
        else:
            st.error(f"You scored {score}/{len(quiz_data)}. Here are the incorrect answers:")
            for question, correct_answer in incorrect_answers:
                st.write(f"Question: {question}, Correct Answer: {correct_answer}")



if __name__ == "__main__":
    main()