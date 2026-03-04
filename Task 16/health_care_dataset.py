import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# -----------------------------
# 1. Create Synthetic Cancer Dataset
# -----------------------------
np.random.seed(42)

n = 300

data = pd.DataFrame({
    "Patient_ID": range(1, n+1),
    "Gender": np.random.choice(["Male", "Female"], n),
    "Age": np.random.randint(1, 80, n),
    "Cancer": np.random.choice(["Yes", "No"], n, p=[0.35, 0.65])
})

# Create Age Group
data["Age_Group"] = data["Age"].apply(
    lambda x: "Child" if x < 18 else "Adult"
)

print(data.head())

# -----------------------------
# 2. How many people affected with cancer?
# -----------------------------
cancer_count = data[data["Cancer"] == "Yes"].shape[0]
print("\nTotal Cancer Patients:", cancer_count)

# -----------------------------
# 3. Cancer affecting Gender
# -----------------------------
plt.figure(figsize=(6,4))
sns.countplot(x="Gender", hue="Cancer", data=data)
plt.title("Cancer Cases by Gender")
plt.show()
plt.figure(figsize=(6,4))
sns.countplot(x="Age_Group", hue="Cancer", data=data)
plt.title("Cancer Cases by Age Group")
plt.show()
# Patient_ID  Gender  Age Cancer Age_Group
#0           1    Male    1     No     Child
#1           2  Female   19     No     Adult
#2           3    Male    2     No     Child
#3           4    Male   53     No     Adult
#4           5    Male   44     No     Adult
#Total Cancer Patients: 94