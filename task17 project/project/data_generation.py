import numpy as np
import pandas as pd

np.random.seed(42)

months = pd.date_range(start="2024-01-01", periods=12, freq="ME")
regions = ["North", "South", "East", "West"]
categories = ["Electronics", "Clothing", "Home", "Sports"]

data = pd.DataFrame({
    "Month": np.repeat(months, len(regions)),
    "Region": regions * len(months),
    "Category": np.random.choice(categories, len(months)*len(regions)),
    "Sales": np.random.randint(2000, 8000, len(months)*len(regions)),
    "Profit": np.random.randint(200, 1500, len(months)*len(regions)),
    "Quantity": np.random.randint(10, 100, len(months)*len(regions)),
    "Discount": np.random.uniform(0, 0.3, len(months)*len(regions))
})

data.to_csv("sales_data.csv", index=False)
print("Dataset saved as sales_data.csv")