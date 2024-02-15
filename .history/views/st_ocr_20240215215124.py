
import pytesseract
import streamlit as st
import pandas as pd
import numpy as np
import cv2
import re
from PIL import ImageGrab
import time

# Define configuration for Tesseract
myconfig = r"-l eng --psm 6 --oem 3"

# Set the path to the Tesseract executable for Windows OS
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Function to filter DataFrame based on the search string
def filter_data(df, search_string):    
    filtered_df = df[df['recipe_name'].str.contains(search_string, case=False)]       
    return filtered_df[['recipe_name', 'stars']]  # Selecting only 'recipe_name' and 'stars' columns


def main():

    dict_recipes = {}
    st.title("📱 Smartphone Live Camera")
    st.caption("Point smartphone camera at the restaurant menu and wait for the results to appear.")

    # Load dataset
    df = pd.read_pickle("../data/recipes.pkl")

    # Initialize the phone camera
    cap = cv2.VideoCapture("http://192.168.2.2:8080/video")

    frame_placeholder = st.empty()

    while True:

        # Read a frame from the webcam
        ret, frame = cap.read()

        # Perform text detection on the frame
        recognized_text = pytesseract.image_to_string(frame, config=myconfig)

        # Display the result
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame_placeholder.image(frame, channels="RGB")
                
        if recognized_text:

            _lines_found = recognized_text.splitlines()

            # Display the results
            for line in _lines_found: 
        
                # Get the substring from the beginning up to the target character
                index = line.find(".")
                substring = line[:index]

                # Remove all non-alphanumeric characters using a regular expression
                clean_string = re.sub(r'[^a-zA-Z0-9\s]', '', substring)
                # print("==", clean_string)

                # Check if search string is not empty
                if len(clean_string) > 8:

                    # Filter dataset based on search string
                    filtered_data = filter_data(df, clean_string)
                    
                    # Display filtered data
                    if not filtered_data.empty:
                        for index, row in filtered_data.iterrows():
                            recipe_name = row['recipe_name']
                            break
                        # print("Filtered Data:")
                        # print(filtered_data)
                        
                        # Calculate the average of 'stars' values
                        total_stars = 0
                        num_recipes = 0
                        if(dict_recipes.get(recipe_name) is not None):
                            continue
                        else:
                            for index, row in filtered_data.iterrows():
                                total_stars += row['stars']
                                num_recipes += 1

                            if num_recipes > 0:
                                average_stars = round(total_stars / num_recipes)  # Round to the nearest integer
                                # Create a table
                                table_data = [
                                    [f"{recipe_name}:", average_stars],
                                    [" ".join(["⭐️" for _ in range(average_stars)])]  # Creating stars using emojis
                                ]
                                st.table(table_data)
                            else:
                                average_stars = 0
                                table_data = [
                                    [f"{recipe_name}:", average_stars],
                                    ["No 'stars' values found."]
                                ]
                                st.table(table_data)
                            import pyttsx3

                            engine = pyttsx3.init()
                            engine.say(recipe_name + "with stars" + str(int(average_stars)))
                            engine.runAndWait()
                            dict_recipes.update({recipe_name: average_stars})
                            print(dict_recipes)
                            
    # Release the webcam and close the OpenCV window
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
