import pickle
from pathlib import Path
import os

import pandas as pd
import streamlit as st


def load_file(path: str) -> pd.DataFrame:
    with open(path, "rb") as f:
        dataset = pickle.load(f)
        return dataset

@st.cache_data
def load_pkl_data(folder: str) -> pd.DataFrame:
    all_datasets = [load_file(file) for file in Path(folder).iterdir()]
    df = pd.concat(all_datasets)
    return df

@st.cache_data
def load_csv_file(folder_path):
    csv_files = [file for file in os.listdir(folder_path) if file.endswith('.csv')]
    if len(csv_files) == 1:
        file_path = os.path.join(folder_path, csv_files[0])
        return pd.read_csv(file_path)
    elif len(csv_files) > 1:
        print("Multiple CSV files found. Please ensure only one CSV file exists in the folder.")
        return None
    else:
        print("No CSV files found in the specified folder.")
        return None