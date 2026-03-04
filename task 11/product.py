import pandas as pd
data = {
    "product_id": [1, 2, 3, 4, 5],
    "product_name": ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"],
    "quantity": [5, 10, 7, 3, 2],
    "price": [50000, 500, 1500, 12000, 8000]
}
df = pd.DataFrame(data)
df["total_price"] = df["quantity"] * df["price"]
top5 = df.sort_values("total_price", ascending=False).head(5)
print(top5)