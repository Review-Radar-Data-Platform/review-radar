import pandas as pd


df = pd.read_csv("./data/RecipeReviewsWithExtendedIngredients.csv")
print(df.columns)
df.rename(columns={'Diet Type': 'diet_type', 'Common Ingredients': 'common_ingredients'}, inplace=True)
df.to_pickle('./data/recipe.pkl')    #to save the dataframe as .pkl