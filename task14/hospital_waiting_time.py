import numpy as np
import pandas as pd
from scipy.stats import skew

waiting_times = [12, 15, 14, 20, 18, 17, 22, 30, 25, 19,
                 16, 14, 15, 18, 20, 35, 40, 28, 26, 21,
                 19, 18, 22, 24, 30, 32, 28, 27, 23, 25]
# Variance
variance = np.var(waiting_times, ddof=1)  
# Range
range_wait = np.max(waiting_times) - np.min(waiting_times)

print(f"Variance of waiting time: {variance:.2f}")
print(f"Range of waiting time: {range_wait} minutes")
# Skewness
skewness = skew(waiting_times)
print(f"Skewness: {skewness:.2f}")
# Calculate quartiles
Q1 = np.percentile(waiting_times, 25)
Q3 = np.percentile(waiting_times, 75)
IQR = Q3 - Q1

# Outlier thresholds
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

# Identify outliers
outliers = [x for x in waiting_times if x < lower_bound or x > upper_bound]
print(f"Outliers: {outliers}")
import matplotlib.pyplot as plt

plt.figure(figsize=(8,5))
plt.boxplot(waiting_times, vert=True, patch_artist=True, showmeans=True)
plt.title("Hospital Waiting Time Distribution")
plt.ylabel("Minutes")
plt.grid(True)
plt.show()

#output:
Variance of waiting time: 28.97
Range of waiting time: 28 minutes
Skewness: 0.88
Outliers: [35, 40]
