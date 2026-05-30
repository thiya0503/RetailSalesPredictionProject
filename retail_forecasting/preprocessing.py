import pandas as pd

def load_data(file):
    return pd.read_csv(file)

def preprocess_data(df):
    df["Date"] = pd.to_datetime(df["Date"])
    df.set_index("Date", inplace=True)
    return df