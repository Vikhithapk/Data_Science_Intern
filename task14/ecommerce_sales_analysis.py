from scipy import stats
import numpy as np

sales = [1200, 1350, 1280, 1420, 1550, 1600, 1580, 1450, 1500, 1320,
         1400, 1380, 1500, 1550, 1600, 1650, 1580, 1620, 1480, 1490,
         1520, 1400, 1380, 1350, 1370, 1450, 1500, 1550, 1600, 1620]

mean_sales = np.mean(sales)
median_sales = np.median(sales)

# Updated syntax for SciPy >=1.11
mode_result = stats.mode(sales, keepdims=True)
mode_sales = mode_result.mode[0]  # Correct indexing now

print("Mean:", mean_sales)
print("Median:", median_sales)
print("Mode:", mode_sales)
import pandas as pd
import numpy as np

sales = [1200, 1350, 1280, 1420, 1550, 1600, 1580, 1450, 1500, 1320,
         1400, 1380, 1500, 1550, 1600, 1650, 1580, 1620, 1480, 1490,
         1520, 1400, 1380, 1350, 1370, 1450, 1500, 1550, 1600, 1620]

mean_sales = np.mean(sales)
median_sales = np.median(sales)
mode_sales = pd.Series(sales).mode()[0]
std_sales = np.std(sales, ddof=1) 
var_sales = np.var(sales, ddof=1)
print("Mean:", mean_sales)
print("Median:", median_sales)
print("Mode:", mode_sales)
print("Standard Deviation:", std_sales)
print("Variance:", var_sales)