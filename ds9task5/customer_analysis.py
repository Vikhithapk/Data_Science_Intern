import numpy as np

# Create customer data
customer_id = np.array([101, 102, 103, 104, 105, 106, 107, 108])
age = np.array([22, 35, 28, 41, 30, 25, 45, 33])
purchase_amount = np.array([250.5, 540.0, 120.75, 890.0, 430.25, 310.5, 650.75, 480.0])
region = np.array(["North", "South", "East", "West", "North", "South", "East", "West"])

# Stack into 2D array
customer_data = np.column_stack((customer_id, age, purchase_amount, region))

print("=" * 60)
print("CUSTOMER DATASET:")
print("=" * 60)
print(customer_data)
print()

# Task 1: Find total customers
total_customers = len(customer_id)
print(f"1. Total Customers: {total_customers}")
print()

# Task 2: Extract purchase column using slicing
purchase_column = customer_data[:, 2]  # Column 2 is purchase_amount
print("2. Purchase Amount Column (Slicing):")
print(purchase_column)
print()

# Task 3: Find average purchase amount
average_purchase = np.mean(purchase_amount)
print(f"3. Average Purchase Amount: ${average_purchase:.2f}")
print()

# Task 4: Find maximum and minimum purchase
max_purchase = np.max(purchase_amount)
min_purchase = np.min(purchase_amount)
print(f"4. Maximum Purchase: ${max_purchase:.2f}")
print(f"   Minimum Purchase: ${min_purchase:.2f}")
print()

# Task 5: Find customers above average purchase
above_average = customer_id[purchase_amount > average_purchase]
above_avg_amounts = purchase_amount[purchase_amount > average_purchase]
print(f"5. Customers Above Average Purchase (${average_purchase:.2f}):")
for cid, amount in zip(above_average, above_avg_amounts):
    print(f"   Customer ID: {cid}, Purchase Amount: ${amount:.2f}")