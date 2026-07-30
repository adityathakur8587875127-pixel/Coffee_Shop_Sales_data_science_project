df = pd.read_excel("Coffee_Shop_Sales.xlsx")
df["revenue"] = df["transaction_qty"] * df["unit_price"]
df["hour"] = pd.to_datetime(df["transaction_time"], format="%H:%M:%S").dt.hour
df["day_of_week"] = df["transaction_date"].dt.day_name()

stores = sorted(df["store_location"].unique())

app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])


app.layout = dbc.Container([

    html.Div(className="app-header", children=[
        html.H1("Coffee Shop Sales Dashboard", className="display-4 mt-3"),
        html.P("Explore revenue trends, categories, and peak hours across stores.")
    ]),

    dbc.Row([
        dbc.Col([
            html.Label("Select Store(s):"),
            dcc.Dropdown(
                id="store-dropdown",
                options=[{"label": s, "value": s} for s in stores],
                value=stores,          # all stores selected by default
                multi=True             # allow selecting more than one
            )
        ], width=6),
    ], className="mb-4"),

    dbc.Row([
        dbc.Col(dcc.Graph(id="daily-revenue-chart"), width=12),
    ]),

    dbc.Row([
        dbc.Col(dcc.Graph(id="category-chart"), width=6),
        dbc.Col(dcc.Graph(id="hourly-chart"), width=6),
    ]),

], fluid=True)


@app.callback(
    Output("daily-revenue-chart", "figure"),
    Output("category-chart", "figure"),
    Output("hourly-chart", "figure"),
    Input("store-dropdown", "value")
)
def update_charts(selected_stores):

    if not selected_stores:
        selected_stores = stores

    filtered = df[df["store_location"].isin(selected_stores)]


    daily = filtered.groupby("transaction_date")["revenue"].sum().reset_index()
    fig_daily = px.line(
        daily, x="transaction_date", y="revenue",
        title="Total Daily Revenue"
    )
    fig_daily.update_layout(xaxis_title="Date", yaxis_title="Revenue ($)")


    category = (
        filtered.groupby("product_category")["revenue"]
        .sum()
        .reset_index()
        .sort_values("revenue", ascending=True)
    )
    fig_category = px.bar(
        category, x="revenue", y="product_category", orientation="h",
        title="Revenue by Category"
    )
    fig_category.update_layout(xaxis_title="Revenue ($)", yaxis_title="")

    hourly = filtered.groupby("hour")["revenue"].sum().reset_index()
    fig_hourly = px.bar(
        hourly, x="hour", y="revenue",
        title="Revenue by Hour of Day"
    )
    fig_hourly.update_layout(xaxis_title="Hour (24-hr)", yaxis_title="Revenue ($)")

    return fig_daily, fig_category, fig_hourly


if __name__ == "__main__":
    app.run(debug=True)
