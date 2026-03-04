import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


np.random.seed(42)


dates = pd.date_range(start="2020-01-01", periods=60, freq="M")

regions = ["North", "South", "East", "West"]

data = pd.DataFrame({
    "Order_Date": np.repeat(dates, len(regions)),
    "Region": regions * len(dates),
    "Sales": np.random.randint(2000, 8000, size=len(dates)*len(regions))
})

print(data.head())

monthly_sales = data.groupby("Order_Date")["Sales"].sum().reset_index()

plt.figure(figsize=(10,5))
sns.lineplot(x="Order_Date", y="Sales", data=monthly_sales)
plt.title("Monthly Sales Trend (5 Years)")
plt.xlabel("Order Date")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.show()

plt.figure(figsize=(8,5))
sns.barplot(x="Region", y="Sales", data=data)
plt.title("Sales Comparison by Region")
plt.xlabel("Region")
plt.ylabel("Average Sales")
plt.show()