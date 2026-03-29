# src/utils.py

import pickle

def load_model():
    with open("models/sales_model.pkl", "rb") as f:
        return pickle.load(f)