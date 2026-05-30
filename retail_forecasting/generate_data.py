import pandas as pd
import numpy as np

dates = pd.date_range(start="2024-01-01", periods=365)

sales = (
    1000
    + np.linspace(0, 500, 365)
    + 100 * np.sin(np.arange(365) / 15)
    + np.random.normal(0, 20, 365)
)

df = pd.DataFrame({
    "Date": dates,
    "Sales": sales.round(0)
})

df.to_csv("sales_data.csv", index=False)

print("sales_data.csv created successfully!")