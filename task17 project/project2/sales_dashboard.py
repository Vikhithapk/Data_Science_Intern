import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Load data
data = pd.read_csv("sales_data.csv")

# Analysis
monthly_sales = data.groupby("Month")["Sales"].sum()
region_sales = data.groupby("Region")["Sales"].sum()
category_sales = data.groupby("Category")["Sales"].sum()
corr = data[["Sales", "Profit", "Quantity", "Discount"]].corr()

# Dashboard layout
fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=(
        "Monthly Sales Trend",
        "Sales by Region",
        "Profit Distribution",
        "Correlation Heatmap"
    )
)

# Line plot
fig.add_trace(
    go.Scatter(x=monthly_sales.index, y=monthly_sales.values,
               mode="lines+markers"),
    row=1, col=1
)

# Bar plot
fig.add_trace(
    go.Bar(x=region_sales.index, y=region_sales.values),
    row=1, col=2
)

# Histogram
fig.add_trace(
    go.Histogram(x=data["Profit"]),
    row=2, col=1
)

# Heatmap
fig.add_trace(
    go.Heatmap(z=corr.values,
               x=corr.columns,
               y=corr.columns),
    row=2, col=2
)

fig.update_layout(
    title="Sales Analysis Dashboard",
    height=700
)

fig.show()