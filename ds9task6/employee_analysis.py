import numpy as np
employee_id = np.array([101, 102, 103, 104, 105])
employee_name = np.array(["Aman", "Riya", "Karan", "Sneha", "Rahul"])
age = np.array([25, 30, 28, 35, 40])
salary = np.array([35000, 50000, 42000, 60000, 55000])
employee_data = np.column_stack((employee_id, employee_name, age, salary))
print("Employee Dataset:\n")
print(employee_data)
total_salary = np.sum(salary)
print("\nTotal Salary:", total_salary)
min_salary = np.min(salary)
print("Minimum Salary:", min_salary)
max_salary = np.max(salary)
print("Maximum Salary:", max_salary)
avg_age = np.mean(age)
print("Average Age:", avg_age)
total_employees = employee_id.size
print("Total Employees:", total_employees)
correlation = np.corrcoef(age, salary)[0,1]
print("Correlation (Age vs Salary):", correlation)

