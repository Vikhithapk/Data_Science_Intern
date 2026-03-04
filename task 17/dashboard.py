import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.io as pio

pio.renderers.default = "browser"

# -----------------------------
# 1. Generate Synthetic Data
# -----------------------------
np.random.seed(42)

months = pd.date_range(start="2024-01-01", periods=12, freq="ME")
regions = ["North", "South", "East", "West"]
categories = ["Electronics", "Clothing", "Home", "Sports"]

data = pd.DataFrame({
    "Month": np.repeat(months, len(regions)),
    "Region": regions * len(months),
    "Category": np.random.choice(categories, len(months)*len(regions)),
    "Sales": np.random.randint(2000, 8000, len(months)*len(regions)),
    "Profit": np.random.randint(200, 1500, len(months)*len(regions)),
    "Quantity": np.random.randint(10, 100, len(months)*len(regions))
})

# Convert month to short name
data["Month_Name"] = data["Month"].dt.strftime("%b")

# -----------------------------
# 2. Aggregations
# -----------------------------
month_order = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

monthly_sales = data.groupby("Month_Name")["Sales"].sum().reindex(month_order)
region_sales = data.groupby("Region")["Sales"].sum()
category_sales = data.groupby("Category")["Sales"].sum()
corr = data[['Sales','Profit','Quantity']].corr()

# -----------------------------
# 3. Dashboard Layout
# -----------------------------
fig = make_subplots(
    rows=3, cols=2,
    specs=[[{"colspan":2}, None],
           [{"type":"bar"}, {"type":"pie"}],
           [{"type":"histogram"}, {"type":"heatmap"}]],
    subplot_titles=(
        "Monthly Sales Trend",
        "Sales by Region",
        "Sales by Category",
        "Profit Distribution",
        "Correlation Heatmap"
    )
)

# -----------------------------
# 4. Charts
# -----------------------------
fig.add_trace(
    go.Scatter(x=monthly_sales.index,
               y=monthly_sales.values,
               mode="lines+markers"),
    row=1, col=1
)

fig.add_trace(
    go.Bar(x=region_sales.index,
           y=region_sales.values),
    row=2, col=1
)

fig.add_trace(
    go.Pie(labels=category_sales.index,
           values=category_sales.values),
    row=2, col=2
)

fig.add_trace(
    go.Histogram(x=data['Profit'], nbinsx=30),
    row=3, col=1
)

fig.add_trace(
    go.Heatmap(
        z=corr.values,
        x=corr.columns,
        y=corr.columns),
    row=3, col=2
)

# -----------------------------
# 5. Layout
# -----------------------------
fig.update_layout(
    height=800,
    width=900,
    title="COMPLETE SALES ANALYTICS DASHBOARD",
    showlegend=False
)

fig.show()