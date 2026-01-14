import pandas as pd

def load_data():
    df = pd.read_csv("app/data/fortnite.csv")
    df["Accuracy"] = df["Accuracy"].str.replace("%", "").astype(float)
    return df
