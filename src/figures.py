import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from .config import TEMPLATE


def sales_trend(df: pd.DataFrame) -> go.Figure:
    """Monthly sales by category with region dropdown, range buttons and slider."""
    regions = ["All"] + sorted(df["Region"].unique())
    categories = sorted(df["Category"].unique())
    fig = go.Figure()
    for region in regions:
        part = df if region == "All" else df[df["Region"] == region]
        monthly = part.groupby(["Category", "Month"], as_index=False)["Sales"].sum()
        for cat in categories:
            sub = monthly[monthly["Category"] == cat]
            fig.add_scatter(x=sub["Month"], y=sub["Sales"], name=cat,
                            mode="lines", visible=region == "All")
    n = len(categories)
    buttons = [
        {"label": region, "method": "update",
         "args": [{"visible": [j // n == i for j in range(len(regions) * n)]}]}
        for i, region in enumerate(regions)
    ]
    fig.update_layout(
        template=TEMPLATE, title="Monthly sales by category", yaxis_title="Sales ($)",
        updatemenus=[{"buttons": buttons, "x": 0, "y": 1.18, "xanchor": "left"}],
        xaxis={"rangeslider": {"visible": True}, "rangeselector": {"buttons": [
            {"count": 6, "label": "6m", "step": "month", "stepmode": "backward"},
            {"count": 1, "label": "1y", "step": "year", "stepmode": "backward"},
            {"step": "all"}]}},
    )
    return fig


def category_bars(df: pd.DataFrame) -> go.Figure:
    """Sub-category sales by year as an animated horizontal bar chart."""
    yearly = df.groupby(["Year", "Category", "Sub-Category"], as_index=False)["Sales"].sum()
    order = yearly.groupby("Sub-Category")["Sales"].sum().sort_values().index.tolist()
    fig = px.bar(
        yearly, x="Sales", y="Sub-Category", color="Category", orientation="h",
        animation_frame="Year", category_orders={"Sub-Category": order},
        range_x=[0, yearly["Sales"].max() * 1.1], template=TEMPLATE,
        title="Sales by sub-category, year by year",
    )
    fig.update_layout(height=620)
    return fig


def state_map(df: pd.DataFrame) -> go.Figure:
    """US state sales by year as an animated choropleth."""
    yearly = df.groupby(["Year", "State", "State Code"], as_index=False)["Sales"].sum()
    return px.choropleth(
        yearly, locations="State Code", locationmode="USA-states", color="Sales",
        hover_name="State", animation_frame="Year", scope="usa",
        range_color=[0, yearly["Sales"].max()], color_continuous_scale="Blues",
        template=TEMPLATE, title="Sales by state, year by year",
    )
