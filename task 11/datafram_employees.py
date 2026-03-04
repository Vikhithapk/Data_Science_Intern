import pandas as pd

df = pd.read_csv("employee.csv")

print("Full DataFrame")
print(df)

print("\nFilter: IT Department")
print(df[df["dept"] == "IT"])

print("\nAverage Salary by Department")
print(df.groupby("dept")["salary"].mean())