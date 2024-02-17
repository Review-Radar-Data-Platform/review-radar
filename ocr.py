'''
Stuffed Pepper Soup
Creamy Macaroni and Cheese
Traditional Lasagna
Cheeseburger Soup
Ravioli Lasagna
Best Ever Potato Soup
'''

import pytesseract
import PIL.Image
import pandas as pd
import re
from pytesseract import Output

# Define configuration for Tesseract
myconfig = r"-l eng --psm 6 --oem 3"

# Function to filter DataFrame based on the search string
def filter_data(df, search_string):
    filtered_df = df[df['recipe_name'].str.contains(search_string, case=False)]
    return filtered_df[['recipe_name', 'stars']]  # Selecting only 'recipe_name' and 'stars' columns

# Load dataset
df = pd.read_pickle("data/recipes_all.pkl")

# OCR Detection
# ocr_data = pytesseract.image_to_data(PIL.Image.open("./images/menu.png"), config=myconfig, output_type=Output.DICT)
# n_boxes = len(ocr_data['text'])
# for i in range(n_boxes):
#     print(int(ocr_data['conf'][i]), ocr_data['text'][i])

ocr_text = pytesseract.image_to_string(PIL.Image.open("./images/menu.png"), config=myconfig)
parts = ocr_text.splitlines()

for part in parts: 
    # Get the substring from the beginning up to the target character
    index = part.find(".")
    substring = part[:index]

    # Remove all non-alphanumeric characters using a regular expression
    clean_string = re.sub(r'[^a-zA-Z0-9\s]', '', substring)
    ## print("==", clean_string)

    # # Check if search string is not empty
    if len(clean_string) > 7:
        # Filter data based on search string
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

            if num_recipes > 0:
                average_stars = round(total_stars / num_recipes)  # Round to the nearest integer
                print(f"Average of all 'stars' values for {clean_string}:", average_stars)
            else:
                print("No 'stars' values found.")

