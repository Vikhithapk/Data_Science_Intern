import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
np.random.seed(42)
n = 300
data = pd.DataFrame({
    "Age": np.random.randint(18, 70, n),
    "Income": np.random.randint(20000, 120000, n),
    "Credit_Score": np.random.randint(300, 850, n),
    "Loan_Amount": np.random.randint(5000, 50000, n),
    "Account_Balance": np.random.randint(1000, 200000, n)
})
print("Sample Data:")
print(data.head())
corr = data.corr(numeric_only=True)
print("\nCorrelation Matrix:")
print(corr)
plt.figure(figsize=(8,6))
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Banking Dataset Correlation Heatmap")
plt.show()