import pandas as pd
customers = pd.DataFrame({
    "customer_id": ["C101", "C102", "C103", "C104"],
    "customer_name": ["Alice", "Bob", "Charlie", "David"],
    "location": ["North", "South", "East", "West"]
})
orders = pd.DataFrame({
    "order_id": [1001, 1002, 1003, 1004, 1005],
    "customer_id": ["C101", "C102", "C101", "C103", "C104"],
    "product": ["Laptop", "Shirt", "Mouse", "Headphones", "Phone"],
    "quantity": [1, 2, 1, 1, 3],
    "price": [1000, 500, 50, 200, 1500]
})
merged_df = pd.merge(customers, orders, on="customer_id")
print(merged_df)