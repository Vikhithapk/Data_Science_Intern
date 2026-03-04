#Task: 
# #ou need to add columns like: 
# #Customer id 
# #order id
#  #gender
#  #age 
# #city
#  #product name
#  #quantity
#  #price 
# #quality
#  #order date
#  #1.remove duplicates orders(order_id)
#  #2.fix the gender column m---male,f--female 
# #3.handle age issues
#  #fill the missing values on the city column by using mode
#  #standardize product category
#  #.convert order date to datetime 
# #.extract month names
#  #.extract day names 
# #.rename columns to lowercase
import pandas as pd
data = {
    "Customer id":[101,102,103,103,104,105],
    "Order id":[1001,1002,1003,1003,1004,1005],
    "Gender":["F","F","F","F","M","M"],
    "Age":[27,None,22,22,29,32],
    "City":["Hyderabad","Banglore",None,None,"Indore","Noida"],
    "Product name":["Headphones","T-shirts","Watches","Watches","Ac","Mobiles"],
    "Quantity":[1,2,3,3,1,4],
    "Price":[1500,700,1500,1500,65000,80000],
    "Quality":["Good","Average","Good","Good","Excellent","Excellent"],
    "Order Date":["2021-05-10","2022-01-01","2023-03-15","2023-03-15","2020-07-20","2022-08-27"]
}
df = pd.DataFrame(data)
df.columns = df.columns.str.lower().str.replace(" ", "_")
df.drop_duplicates(subset=["order_id"], inplace=True)
df["gender"] = df["gender"].str.lower()
df["gender"] = df["gender"].replace({"m":"male","f":"female"})
df["age"] = df["age"].fillna(df["age"].mean()).astype(int)
df["city"] = df["city"].fillna(df["city"].mode()[0])
df["product_name"] = df["product_name"].str.lower()
df["order_date"] = pd.to_datetime(df["order_date"])
df["order_month"] = df["order_date"].dt.month_name()
df["order_day"] = df["order_date"].dt.day_name()
df.to_csv("cleaned_ecommerce.csv", index=False)
print(df)
#total revenue
# top cities by sales
# category wise sales
import pandas as pd
df = pd.read_csv("cleaned_ecommerce.csv")

df["order_date"] = pd.to_datetime(df["order_date"])

df["total_price"] = df["price"] * df["quantity"]

total_revenue = df["total_price"].sum()
print(f"Total Revenue: ₹{total_revenue}")

city_sales = df.groupby("city")["total_price"].sum().sort_values(ascending=False)
print("\nTop Cities by Sales:")
print(city_sales)
category_sales = df.groupby("product_name")["total_price"].sum().sort_values(ascending=False)
print("\nCategory-wise Sales:")
print(category_sales)
