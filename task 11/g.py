import pyodbc
import pandas as pd

server = r"LAPTOP-Q3G6FU3V\SQLEXPRESS"
database = "irisdata"

conn = pyodbc.connect(f"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE={database};Trusted_Connection=yes;")
df = pd.read_sql("SELECT * FROM iris", conn)
print(df.head())google