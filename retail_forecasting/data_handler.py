import pandas as pd

def load_data(file):
    try:
        data = pd.read_csv(file)
        return data
    except Exception as e:
        print("Error loading file:", e)
        return None