import pandas as pd
df = pd.read_pickle("./data/final_dataset.pkl")
df_group = df.groupby(['recipe_name', "meal_type", "cuisine_type"])['sentiment'].mean().reset_index()
print(df_group.columns)

# General sort
print(df_group.sort_values(by='sentiment', ascending=False).reset_index(drop=True))

# Group by meal_type and sort
print(df_group[df_group["meal_type"] == "Appetizer"].sort_values(by='sentiment', ascending=False).reset_index(drop=True))


df_cusine_type_grouped = df.groupby(["cuisine_type"])['sentiment'].mean().reset_index()
print(df_cusine_type_grouped.sort_values(by='sentiment', ascending=False).reset_index(drop=True))

