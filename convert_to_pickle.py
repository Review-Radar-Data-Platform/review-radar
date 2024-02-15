import pandas as pd


df = load_csv_file("./data/recipes.csv")
df.to_pickle('./data/recipes.pkl')    #to save the dataframe as .pkl