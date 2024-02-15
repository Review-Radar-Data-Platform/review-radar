import pandas as pd

df_hospitality = pd.read_pickle("./data/final_recipes_with_cuisine_and_meal_type.pkl")
print(df_hospitality)
print(df_hospitality.columns)
df_recipes = pd.read_pickle("./data/recipes.pkl")
print(df_recipes)
df = pd.merge(df_recipes, df_hospitality, on='recipe_name', how='inner')  # 'how' can be 'inner', 'outer', 'left', or 'right'
print(df)
df.to_pickle("./data/final_dataset.pkl")
print(df.columns)