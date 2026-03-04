import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
salaries = [25000, 30000, 28000, 35000, 40000, 42000, 38000, 45000, 50000, 32000,
            36000, 37000, 48000, 50000, 55000, 60000, 58000, 62000, 47000, 49000,
            52000, 45000, 43000, 41000, 39000, 46000, 48000, 50000, 55000, 60000]
# Quartiles
Q1 = np.percentile(salaries, 25)
Q2 = np.percentile(salaries, 50)  # Median
Q3 = np.percentile(salaries, 75)
print("Salary Quartiles:")
print(f"Q1 (25th percentile): ₹{Q1}")
print(f"Q2 (Median / 50th percentile): ₹{Q2}")
print(f"Q3 (75th percentile): ₹{Q3}")
# Boxplot
plt.figure(figsize=(8,5))
plt.boxplot(salaries, vert=True, patch_artist=True, showmeans=True)
plt.title("Salary Distribution Boxplot")
plt.ylabel("Salary (₹)")
plt.grid(True)
plt.show()