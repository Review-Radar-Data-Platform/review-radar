import pandas as pd


df = pd.read_csv("./data/RecipeReviewsNew2.csv")
df.to_pickle('./data/recipes.pkl')    #to save the dataframe as .pkl