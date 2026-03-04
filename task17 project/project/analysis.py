import pandas as pd

data = pd.read_csv("sales_data.csv")

print("\nFirst 5 rows:")
print(data.head())

print("\nSummary statistics:")
print(data.describe())

print("\nSales by Region:")
print(data.groupby("Region")["Sales"].sum())

print("\nSales by Category:")
print(data.groupby("Category")["Sales"].sum())

print("\nCorrelation Matrix:")
print(data[["Sales", "Profit", "Quantity", "Discount"]].corr())