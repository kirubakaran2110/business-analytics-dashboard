# src/train_model.py

import pickle
from sklearn.linear_model import LinearRegression
from data_preprocessing import load_and_clean_data

def train():
    df = load_and_clean_data("data/sales.csv")

    X = df[['Month']]
    y = df['Sales']

    model = LinearRegression()
    model.fit(X, y)

    with open("models/sales_model.pkl", "wb") as f:
        pickle.dump(model, f)

    print("Model trained and saved!")

if __name__ == "__main__":
    train()