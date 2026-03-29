# src/data_preprocessing.py

import pandas as pd

def load_and_clean_data(path):
    df = pd.read_csv(path)

    # Convert date
    df['Order Date'] = pd.to_datetime(df['Order Date'])

    # Remove duplicates
    df = df.drop_duplicates()

    # Handle missing
    df = df.dropna()

    # Feature engineering
    df['Year'] = df['Order Date'].dt.year
    df['Month'] = df['Order Date'].dt.month

    return df