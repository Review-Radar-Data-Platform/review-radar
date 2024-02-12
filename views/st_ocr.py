
import pytesseract
import streamlit as st
import pandas as pd
import numpy as np
import cv2
import re
from PIL import ImageGrab
import time

# Define configuration for Tesseract
myconfig = r"--psm 6 --oem 3"

# Set the path to the Tesseract executable for Windows OS
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Function to filter DataFrame based on the search string
def filter_data(df, search_string):
    if len(search_string) < 5:
        return ''
    filtered_df = df[df['recipe_name'].str.contains(search_string, case=False)]    
    return filtered_df[['recipe_name', 'stars']]  # Selecting only 'recipe_name' and 'stars' columns

# Function to capture the screen
def capture_screen(bbox=(300, 300, 1500, 1000)):
    cap_scr = np.array(ImageGrab.grab(bbox))
    cap_scr = cv2.cvtColor(cap_scr, cv2.COLOR_RGB2BGR)
    return cap_scr

def main():

    st.title("Smartphone Live Camera")
    st.caption("Powered by OpenCV, Streamlit")

    # Load dataset
    df = pd.read_pickle("./data/recipes.pkl")

    # Initialize the phone camera
    cap = cv2.VideoCapture("http://192.168.1.4:8080/video")

    frame_placeholder = st.empty()

    found_recipes = False    

    while found_recipes == False:

        # Read a frame from the webcam
        ret, frame = cap.read()

        # Perform text detection on the frame
        recognized_text = pytesseract.image_to_string(frame)

        # Perform bounding box detection using Tesseract's built-in capabilities
        d = pytesseract.image_to_data(frame, config=myconfig, output_type=pytesseract.Output.DICT)

        # Display the result
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame_placeholder.image(frame, channels="RGB")
                
        if recognized_text:

            _recipes_found = recognized_text.splitlines()

            # Display the results
            for part in _recipes_found: 
        
                # Get the substring from the beginning up to the target character
                index = part.find(".")
                substring = part[:index]

                # Remove all non-alphanumeric characters using a regular expression
                clean_string = re.sub(r'[^a-zA-Z0-9\s]', '', substring)
                # print("==", clean_string)

                # Check if search string is not empty
                if clean_string:
                    # Filter dataset based on search string
                    filtered_data = filter_data(df, clean_string)

                    # Display filtered data
                    if not filtered_data.empty:
                        # print("Filtered Data:")
                        # print(filtered_data)
                        
                        # Calculate the average of 'stars' values
                        total_stars = 0
                        num_recipes = 0
                        for index, row in filtered_data.iterrows():
                            total_stars += row['stars']
                            num_recipes += 1

                        if num_recipes > 7:
                            average_stars = round(total_stars / num_recipes)  # Round to the nearest integer
                            # Create a table
                            table_data = [
                                [f"{clean_string}:", average_stars],
                                [" ".join(["⭐️" for _ in range(average_stars)])]  # Creating stars using emojis
                            ]
                            st.table(table_data)
                            found_recipes = True
                        else:
                            st.write("No 'stars' values found.")
                    # else:
                    #     st.write("No matching rows found.")
                            
    # Release the webcam and close the OpenCV window
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
