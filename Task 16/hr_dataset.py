import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
np.random.seed(42)
n = 300
departments = ["HR", "IT", "Finance", "Marketing", "Sales"]
hr_data = pd.DataFrame({
    "Employee_ID": range(1, n+1),
    "Department": np.random.choice(departments, n),
    "Age": np.random.randint(22, 60, n),
    "Experience_Years": np.random.randint(1, 25, n),
    "Salary": np.random.normal(50000, 12000, n).round(2)
})
hr_data.loc[np.random.choice(hr_data.index, 5), "Salary"] = [120000, 150000, 200000, 180000, 160000]
print("Sample Data:")
print(hr_data.head())
plt.figure(figsize=(8,5))
sns.boxplot(x="Department", y="Salary", data=hr_data)
plt.title("Salary Distribution by Department")
plt.xticks(rotation=30)
plt.show()
Q1 = hr_data["Salary"].quantile(0.25)
Q3 = hr_data["Salary"].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
outliers = hr_data[(hr_data["Salary"] < lower_bound) |
                   (hr_data["Salary"] > upper_bound)]
print("\nDetected Outliers:")
print(outliers)
plt.figure(figsize=(8,5))
sns.scatterplot(x="Experience_Years", y="Salary", data=hr_data)
plt.scatter(outliers["Experience_Years"],
            outliers["Salary"],
            marker="o",
            s=100)
plt.title("Salary vs Experience (Outliers Highlighted)")
plt.xlabel("Experience (Years)")
plt.ylabel("Salary")
plt.show()
#Sample Data:
#   Employee_ID Department  Age  Experience_Years    Salary
#0            1  Marketing   58                16  42776.38
#1            2      Sales   45                13  59123.01
#2            3    Finance   50                14  63275.95
#3            4      Sales   52                 3  59259.66
#4            5      Sales   56                 6  41319.93

#Detected Outliers:
#     Employee_ID Department  Age  Experience_Years    Salary
#67            68         IT   40                22  180000.0
#88            89  Marketing   37                 6  200000.0
#97            98         IT   33                20  160000.0
#119          120         IT   45                 2  150000.0
#268          269      Sales   36                19  120000.0
