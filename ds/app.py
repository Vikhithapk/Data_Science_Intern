import streamlit as st
import pandas as pd

st.title("Employee Filter App")

# Load CSV
@st.cache_data
def load_data():
    return pd.read_csv("employees.csv")

df = load_data()

st.header("All Employees")
st.dataframe(df)

# Filter salary > 50,000
st.header("Employees with Salary > 50,000")
high_salary = df[df["Salary"] > 50000]
st.dataframe(high_salary)

# Role selection
st.header("Role Based Content")
role = st.selectbox("Select your role", df["Role"].unique())

if role == "Manager":
    st.success("Welcome Manager ")
    st.write("You can view all employee records.")
    st.dataframe(df)

elif role == "Developer":
    st.info("Welcome Developer ")
    st.write("Here are IT department employees:")
    st.dataframe(df[df["Department"] == "IT"])

elif role == "Analyst":
    st.warning("Welcome Analyst ")
    st.write("Here is salary analysis:")
    st.write("Average Salary:", df["Salary"].mean())

else:
    st.write("Role content not defined.")
