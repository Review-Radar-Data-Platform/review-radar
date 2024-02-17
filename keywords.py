import pandas as pd
import nltk
from nltk.tokenize import word_tokenize
from nltk.tag import pos_tag
from nltk.corpus import stopwords

# Load dataset
df = pd.read_pickle("data/recipes_all.pkl")

# Text data from 'text' column
text_data = df['text'].tolist()

# Tokenize and tag parts of speech for each review
def preprocess_text(text):
    tokens = word_tokenize(text)
    tagged_tokens = pos_tag(tokens)
    return tagged_tokens

# Filter out non-food-related words based on parts of speech
def filter_food_keywords(tagged_tokens):
    food_keywords = []
    for token, tag in tagged_tokens:
        if tag.startswith('NN'):  # Nouns and noun phrases
            food_keywords.append(token.lower())
    return food_keywords

# Main function to extract food-related keywords from text data
def extract_food_keywords(text_data):
    food_keywords_list = []
    for text in text_data:
        tagged_tokens = preprocess_text(text)
        food_keywords = filter_food_keywords(tagged_tokens)
        food_keywords_list.extend(food_keywords)
    return food_keywords_list

# Extract food-related keywords
food_keywords = extract_food_keywords(text_data)

# Remove stopwords
stop_words = set(stopwords.words('english'))
food_keywords = [word for word in food_keywords if word not in stop_words]

# Display top food-related keywords
keywords_frequency = nltk.FreqDist(food_keywords)
top_keywords = keywords_frequency.most_common(20)
print("Top food-related keywords:")
for keyword, frequency in top_keywords:
    print(keyword, "-", frequency)