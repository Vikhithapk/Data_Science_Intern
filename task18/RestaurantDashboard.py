import dash
from dash import dcc, html, Input, Output
import plotly.express as px
import pandas as pd
import numpy as np

# ----------------------------
# Generate Synthetic Restaurant Data
# ----------------------------
np.random.seed(42)

dates = pd.date_range("2024-01-01", "2024-12-31")
locations = ["New York", "Chicago", "Los Angeles", "Houston"]
items = ["Burger", "Pizza", "Pasta", "Sandwich", "Salad"]

data = []
for date in dates:
    for location in locations:
        for item in items:
            quantity = np.random.randint(10, 150)
            price = np.random.randint(5, 25)
            sales = quantity * price
            profit = round(sales * np.random.uniform(0.2, 0.4), 2)

            data.append({
                "Date": date,
                "Location": location,
                "Item": item,
                "Quantity": quantity,
                "Sales": sales,
                "Profit": profit
            })

df = pd.DataFrame(data)

# ----------------------------
# Initialize Dash App
# ----------------------------
app = dash.Dash(__name__)
app.title = "Restaurant Business Dashboard"

# ----------------------------
# Layout
# ----------------------------
app.layout = html.Div([

    html.H1("🍽️ Restaurant Business Analytics Dashboard",
            style={"textAlign": "center"}),

    # Filters
    html.Div([
        dcc.Dropdown(
            id="location-filter",
            options=[{"label": l, "value": l} for l in df["Location"].unique()],
            value="New York",
            clearable=False,
            style={"width": "30%"}
        ),

        dcc.Dropdown(
            id="item-filter",
            options=[{"label": i, "value": i} for i in df["Item"].unique()],
            value="Burger",
            clearable=False,
            style={"width": "30%"}
        ),

        dcc.DatePickerRange(
            id="date-filter",
            start_date=df["Date"].min(),
            end_date=df["Date"].max(),
            style={"width": "35%"}
        )
    ], style={"display": "flex", "justifyContent": "space-between"}),

    html.Br(),

    # KPI Cards
    html.Div([
        html.Div(id="kpi_sales", style={"width": "30%", "textAlign": "center"}),
        html.Div(id="kpi_profit", style={"width": "30%", "textAlign": "center"}),
        html.Div(id="kpi_quantity", style={"width": "30%", "textAlign": "center"})
    ], style={"display": "flex", "justifyContent": "space-around"}),

    html.Br(),

    # Charts
    dcc.Graph(id="sales-trend"),
    dcc.Graph(id="profit-location"),
    dcc.Graph(id="item-performance")
])

# ----------------------------
# Callback
# ----------------------------
@app.callback(
    Output("sales-trend", "figure"),
    Output("profit-location", "figure"),
    Output("item-performance", "figure"),
    Output("kpi_sales", "children"),
    Output("kpi_profit", "children"),
    Output("kpi_quantity", "children"),
    Input("location-filter", "value"),
    Input("item-filter", "value"),
    Input("date-filter", "start_date"),
    Input("date-filter", "end_date"),
)
def update_dashboard(location, item, start_date, end_date):

    filtered = df[
        (df["Location"] == location) &
        (df["Item"] == item) &
        (df["Date"] >= pd.to_datetime(start_date)) &
        (df["Date"] <= pd.to_datetime(end_date))
    ]

    if filtered.empty:
        return {}, {}, {}, "No Data", "No Data", "No Data"

    total_sales = filtered["Sales"].sum()
    total_profit = filtered["Profit"].sum()
    total_quantity = filtered["Quantity"].sum()

    # Sales Trend
    sales_fig = px.line(
        filtered.groupby("Date")["Sales"].sum().reset_index(),
        x="Date",
        y="Sales",
        title="Sales Trend"
    )

    # Profit by Location
    profit_fig = px.bar(
        filtered.groupby("Location")["Profit"].sum().reset_index(),
        x="Location",
        y="Profit",
        title="Profit by Location"
    )

    # Item Performance
    item_fig = px.pie(
        filtered.groupby("Item")["Sales"].sum().reset_index(),
        names="Item",
        values="Sales",
        title="Item Contribution"
    )

    return (
        sales_fig,
        profit_fig,
        item_fig,
        html.H3(f"Total Sales: ${total_sales:,.0f}"),
        html.H3(f"Total Profit: ${total_profit:,.0f}"),
        html.H3(f"Total Quantity: {total_quantity}")
    )

# ----------------------------
# Run App
# ----------------------------
if __name__ == "__main__":
    app.run(debug=True)