import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
np.random.seed(42)
days = np.arange(1, 101)
sales = np.cumsum(np.random.randint(50, 150, 100))
profit = sales - np.random.randint(1000, 3000, 100)
customers = np.random.randint(20, 100, 100)
fig = make_subplots(
    rows=3, cols=2,
    specs=[
        [{"colspan": 2}, None],
        [{"type": "scatter"}, {"type": "bar"}],
        [{"type": "pie"}, {"type": "indicator"}]
    ],
    subplot_titles=(
        "Sales & Profit Trend",
        "Customer Growth",
        "Daily Customers",
        "Revenue Distribution",
        "KPI Performance"
    )
)
fig.add_trace(
    go.Scatter(
        x=days,
        y=sales,
        mode="lines",
        name="Sales"
    ),
    row=1, col=1
)
fig.add_trace(
    go.Scatter(
        x=days,
        y=profit,
        mode="lines",
        name="Profit"
    ),
    row=1, col=1
)
fig.add_trace(
    go.Scatter(
        x=days,
        y=customers,
        mode="markers",
        name="Customers"
    ),
    row=2, col=1
)
monthly_sales = np.array_split(sales, 5)
monthly_sum = [m.sum() for m in monthly_sales]
fig.add_trace(
    go.Bar(
        x=["M1","M2","M3","M4","M5"],
        y=monthly_sum,
        name="Monthly Sales"
    ),
    row=2, col=2
)
fig.add_trace(
    go.Pie(
        labels=["Product A","Product B","Product C"],
        values=[40, 35, 25],
        hole=0.4
    ),
    row=3, col=1
)
fig.add_trace(
    go.Indicator(
        mode="gauge+number+delta",
        value=np.mean(profit),
        delta={'reference': 5000},
        gauge={
            'axis': {'range': [0, 15000]},
        },
        title={'text': "Avg Profit"}
    ),
    row=3, col=2
)
fig.update_layout(
    updatemenus=[
        dict(
            buttons=[
                dict(label="Show All",
                     method="update",
                     args=[{"visible": [True]*6}]),
                dict(label="Only Sales",
                     method="update",
                     args=[{"visible": [True, False, False, False, False, False]}]),
                dict(label="Only Customers",
                     method="update",
                     args=[{"visible": [False, False, True, False, False, False]}])
            ],
            direction="down",
            showactive=True,
            x=0.1,
            y=1.15
        )
    ]
)
fig.update_xaxes(
    rangeslider_visible=True,
    row=1, col=1
)
fig.update_layout(
    height=850,
    width=850,
    title="🚀 Industry-Level Interactive Business Dashboard",
    template="plotly_dark"
)
fig.show()