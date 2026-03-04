import numpy as np
import pandas as pd

data = {
    "customer_id":[101,102,103,103,104,105],
    "Name":["swathi","keerthana","supriya","supriya","Ajay","Manikanta"],
    "Age":[27,None,22,22,29,32],
    "salary":[50000,None,45000,45000,-15000,-25000],
    "Gender":["Female","Female","F","F","M","M"],
    "city":["Hyderabad","Banglore",None,None,"Indore","Noida"],
    "Purchase":[5000,2000,3000,3000,3500,3800],
    "Joining_date":["2021-05-10","2022-01-01","2023-03-15","2023-03-15","2020-07-20","2022-08-27"]
}

df = pd.DataFrame(data)
print(df)
#output:
 #  customer_id       Name   Age   salary  Gender       city  Purchase Joining_date
#0          101     swathi  27.0  50000.0  Female  Hyderabad      5000   2021-05-10
#1          102  keerthana   NaN      NaN  Female   Banglore      2000   2022-01-01
#2          103    supriya  22.0  45000.0       F       None      3000   2023-03-15
#3          103    supriya  22.0  45000.0       F       None      3000   2023-03-15
#4          104       Ajay  29.0 -15000.0       M     Indore      3500   2020-07-20
#5          105  Manikanta  32.0 -25000.0       M      Noida      3800   2022-08-27
df['Gender']=df['Gender'].str.lower()
print(df)
#output:
 #  customer_id       Name   Age   salary  Gender       city  Purchase Joining_date
#0          101     swathi  27.0  50000.0  female  Hyderabad      5000   2021-05-10
#1          102  keerthana   NaN      NaN female   Banglore      2000   2022-01-01
#2          103    supriya  22.0  45000.0      f       None      3000   2023-03-15
#3          103    supriya  22.0  45000.0      f       None      3000   2023-03-15
#4          104       Ajay  29.0 -15000.0      m     Indore      3500   2020-07-20
#5          105  Manikanta  32.0 -25000.0      m      Noida      3800   2022-08-27
df['Gender']=df['Gender'].replace({
    "m":"male",
    "f":"female"
})
print(df)
#output:
 #  customer_id       Name   Age   salary  Gender       city  Purchase Joining_date
#0          101     swathi  27.0  50000.0  female  Hyderabad      5000   2021-05-10
#1          102  keerthana   NaN      NaN  female   Banglore      2000   2022-01-01
#2          103    supriya  22.0  45000.0    female       None      3000   2023-03-15
#3          103    supriya  22.0  45000.0    female       None      3000   2023-03-15
#4          104       Ajay  29.0 -15000.0    male     Indore      3500   2020-07-20
#5          105     Manikanta   NaN -25,NaN    male      Noida      38,NaN   NaN
df["Name"]=df["Name"].str.lower()
print(df)
#output:
    #  customer_id       Name   Age   salary  Gender       city  Purchase Joining_date
#0          101     swathi  27.0  50000.0  female  Hyderabad      5000   2021-05-10
#1          102  keerthana   NaN      NaN  female   Banglore      2000   2022-01-01
#2          103    supriya  22.0  45000.0    female       None      3000   2023-03-15
#3          103    supriya  22.0  45000.0    female       None      3000   2023-03-15
#4          104       Ajay  29.0 -15000.0    male     Indore      3500   2020-07-20
#5          105  manikanta  32.0 -25000.0    male      Noida      3800   2022-08-27
x=df["Age"].mean()
print(x)
#output: 26.4
y=df["salary"].mean()
print(y)
#output: 20000.0
df["Age"].fillna(26.4,inplace=True)
print(df)
#output:
    #  customer_id       Name   Age   salary  Gender       city  Purchase Joining_date
#0          101     swathi  27.0  50000.0 female  Hyderabad      5000   2021-05-10
#1          102  keerthana  26.4  16666.666 female   Banglore      2000   2022-01-01
#2          103    supriya  22.0  45000.0    female       None      3000   2023-03-15
#3          103    supriya  22.0  45000.0    female       None      3000   2023-03-15 
#4          104       Ajay  29.0 -15000.0    male     Indore      3500   2020-07-20
#5          105  manikanta  32.0 -25000.0    male      Noida      3800   2022-08-27
df["salary"].fillna(16666.666,inplace=True)
print(df)
#output:
    #  customer_id       Name   Age   salary  Gender       city  Purchase Joining_date
#0          101     swathi  27.0  50000.0 female  Hyderabad      5000   2021-05-10
#1          102  keerthana  26.4  16666.666 female   Banglore      2000   2022-01-01
#2          103    supriya  22.0  45000.0    female       None      3000   2023-03-15
#3          103    supriya  22.0  45000.0    female       None      3000   2023-03-15 
#4          104       Ajay  29.0 -15000.0    male     Indore      3500   2020-07-20
#5          105     Manikanta   NaN -25,NaN    male      Noida      NaN   NaN
df['salary']=df['salary'].abs()
print(df)
#output:
    #  customer_id       Name   Age   salary  Gender       city  Purchase Joining_date
#0          101     swathi  27.0  50000.0 female  Hyderabad      5000   2021-05-10
#1          102  keerthana  26.4  16666.666 female   Banglore      2000   2022-01-01
#2          103    supriya  22.0  45000.0    female       None      3000   2023-03-15
#3          103    supriya  22.0  45000.0    female       None      3000   2023-03-15 
#4          104       Ajay  29.0 -15000.0    male     Indore      3500   2020-07-20
#5          105     Manikanta   NaN -25,NaN    male      Noida      NaN   NaN
df["salary"].fillna(df["salary"].median(),inplace=True)
print(df)
#output:
    #  customer_id       Name   Age   salary  Gender       city  Purchase Joining_date
#0          101     swathi  27.0  50000.0 female  Hyderabad      5000   2021-05-10
#1          102  keerthana  26.4  16666.666 female   Banglore      2000   2022-01-01
#2          103    supriya  22.0  45000.0    female       None      3000   2023-03-15
#3          103    supriya  22.0  45000.0    female       None      3000   2023-03-15
#4          104       Ajay  29.0  15000.0   male     Indore      3500   2020-07-20
#5          105  manikanta  32.0  15000.0    male      Noida      3800   2022-08-27
x=df['city'].mode()[0]
print(x)
df['city'].fillna(x,inplace=True)
print(df)
#output:
    #  customer_id       Name   Age   salary  Gender       city  Purchase Joining_date
#0          101     swathi  27.0  50000.0 female  Hyderabad      5000   2021-05-10
#1          102  keerthana  26.4  16666.666 female   Banglore      2000   2022-01-01
#2          103    supriya  22.0  45000.0    female   Banglore      3000   2023-03-15
#3          103    supriya  22.0  45000.0    female   Banglore      3000   2023-03-15
#4          104       Ajay  29.0  15000.0   male     Indore      3500   2020-07-20
#5          105     Manikanta   NaN -25,NaN    male      Noida      NaN   NaN
df.to_csv("customers.csv")
df1=pd.read_csv("customers.csv")
print(df1)
df["Joining_date"]=pd.to_datetime(df["Joining_date"])
df["join_month"]=df["Joining_date"].dt.month_name()
print("Joining_date:",df["Joining_date"])
print("join_month:",df["join_month"])
#output:
#Joining_date: 0   2021-05-10
#1   2022-01-01
#2   2023-03-15
#3   2023-03-15
#4   2020-07-20
#5   2022-08-27
#Name: Joining_date, dtype: datetime64[ns]
print("join_month")
#0       May
#1     January
#2       March
#3       March
#4     July
#5     August
#Name: join_month, dtype: object
df["join_day"]=df["Joining_date"].dt.day_name()
print("join_day:",df["join_day"])
#check missing values
df.isnull().sum()
#output:
#customer_id    0 
#Name           0
#Age            0
#salary         0
#Gender         0
#city           0
#drop missing values
df.dropna()
#drop specific column
df.dropna(subset=["Age"])
#fill missing values
df["Age"].fillna(df["Age"].mean(),inplace=True)
df["city"].fillna(df["city"].mode(),inplace=True)
df["salary"].fillna(df["salary"].median(),inplace=True)
#2.Remove duplicates
#remove the repeated rows
df.drop_duplicates(inplace=True)
print(df)
#to check duplicates
df.duplicated().sum()
#wrong data
#irrelevant information
#example age=250(wrong data)
df[df["Age"]>=100]
#remove wrong data
df=df[df["Age"]<100]
print(df)
#example salary=-15000(wrong data)
df[df["salary"]<0]
#remove wrong data
df=df[df["salary"]>=0]
print(df)
#4.data type correction
#df.dtypes
df["Age"]=df["Age"].astype(int)
print(df.dtypes)
#output:
#customer_id     int64 
#Name           object
#Age             int32
#salary         float64
#Gender         object
#city           object
#Purchase        int64
#Joining_date    datetime64[ns]
#join_month      object
#join_day        object
#5.wrong format
#ex:joining data
df["Joining_date"]=pd.to_datetime(df["Joining_date"])
print(df["Joining_date"])
#output:
#0   2021-05-10
#1   2022-01-01
#2   2023-03-15
#3   2020-07-20
#4   2022-08-27
#Name: Joining_date, dtype: datetime64[ns]

#output:
#0    female
#1    female
#2   female 
#3    male
#4    male
#Name: gender, dtype: object
#Task:
#ou need to add columns like:
#Customer id
#order id
#gender
#age
#city
#product name
#quantity
#price
#quality
#order date
#1.remove duplicates orders(order_id)
#2.fix the gender column m---male,f--female
#3.handle age issues
#fill the missing values on the city column by using mode
#standardize product category
#.convert order date to datetime
#.extract month names
#.extract day names
#.rename columns to lowercase
