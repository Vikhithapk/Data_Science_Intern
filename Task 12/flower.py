import pandas as pd
import numpy as np
df = pd.read_csv("iris.csv")
df_cleaned = df.drop_duplicates().copy()
df_cleaned.to_csv("iris.csv", index=False)
print(df)
print(df.head())
print(df.info())
print(df.describe())
print(df.tail())
print(df.shape)
print(df.size)
print(df.columns)
print(df.index)
print(df.dtypes)
print(df.keys())
print(df.values)

# Step 5: Example calculations
print("Max sepal length:", df['sepal_length'].max())
print("Min petal length:", df['petal_length'].min())
print("Unique species:", df['species'].unique())
print("Species counts:\n", df['species'].value_counts())
