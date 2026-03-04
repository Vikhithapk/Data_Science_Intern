import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.io as pio
pio.renderers.default = "browser"
np.random.seed(42)
months = pd.date_range(start="2024-01-01", periods=12, freq="ME")
regions = ["North", "South", "East", "West"]

data = pd.DataFrame({
    "Month": np.repeat(months, len(regions)),
    "Region": regions * len(months),
    "Sales": np.random.randint(2000, 8000, len(months)*len(regions)),
    "Profit": np.random.randint(200, 1500, len(months)*len(regions)),
    "Quantity": np.random.randint(10, 100, len(months)*len(regions)),
    "Discount": np.random.uniform(0, 0.3, len(months)*len(regions))
})
monthly_sales = data.groupby("Month")["Sales"].sum().reset_index()
region_sales = data.groupby("Region")["Sales"].sum().reset_index()
corr = data[["Sales", "Profit", "Quantity", "Discount"]].corr()
fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=(
        "Monthly Sales Trend",
        "Sales by Region",
        "Correlation Heatmap",
        "Profit Distribution"
    )
)
fig.add_trace(
    go.Scatter(
        x=monthly_sales["Month"],
        y=monthly_sales["Sales"],
        mode="lines+markers"
    ),
    row=1, col=1
)
fig.add_trace(
    go.Bar(
        x=region_sales["Region"],
        y=region_sales["Sales"]
    ),
    row=1, col=2
)
fig.add_trace(
    go.Heatmap(
        z=corr.values,
        x=corr.columns,
        y=corr.columns
    ),
    row=2, col=1
)
fig.add_trace(
    go.Histogram(
        x=data["Profit"]
    ),
    row=2, col=2
)
fig.update_layout(
    title="Sales Analytics Dashboard",
    height=700,
    showlegend=False
)
fig.show()