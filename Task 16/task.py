import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Set random seed for reproducibility
np.random.seed(42)

# Create synthetic data
n = 300

data = pd.DataFrame({
    "Date": pd.date_range(start="2024-01-01", periods=n, freq="D"),
    "Region": np.random.choice(["North", "South", "East", "West"], n),
    "Category": np.random.choice(["Electronics", "Clothing", "Home", "Sports"], n),
    "Sales": np.random.normal(500, 120, n).round(2),
    "Profit": np.random.normal(80, 30, n).round(2),
    "Quantity": np.random.randint(1, 20, n),
    "Discount": np.random.uniform(0, 0.3, n).round(2),
    "Customer_Age": np.random.randint(18, 65, n)
})
print(data.head())
sns.histplot(data["Sales"], kde=True)
plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.show()
sns.boxplot(x="Category", y="Sales", data=data)

plt.title("Sales Distribution by Category")
plt.xlabel("Product Category")
plt.ylabel("Sales Amount")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()
sns.barplot(x="Region",y="Profit",data=data)
plt.title("Average Profit by Region")
plt.xlabel("Region")
plt.ylabel("Average Profit")
plt.show()
sns.scatterplot(x="Discount", y="Sales", data=data)
plt.title("Sales vs. Discount")
plt.xlabel("Discount")
plt.ylabel("Sales")
plt.show()
sns.countplot(x="Region",data=data)
plt.title("Number of Sales by Region")
plt.xlabel("Region")
plt.ylabel("Count")
plt.show()
sns.jointplot(data)
plt.show()
sns.pairplot(data=data)
plt.show()