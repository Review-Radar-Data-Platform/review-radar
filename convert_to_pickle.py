import pandas as pd

from data import load_csv_file

df = load_csv_file("./data")
df.to_pickle('./data/recipes.pkl')    #to save the dataframe as .pkl