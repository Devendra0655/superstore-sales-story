import pandas as pd


def trend_insight(df: pd.DataFrame) -> str:
    """Markdown summary of the monthly trend: peak month, seasonality, growth."""
    monthly = df.groupby("Month")["Sales"].sum()
    q4_share = df.loc[df["Order Date"].dt.month >= 11, "Sales"].sum() / df["Sales"].sum()
    growth = df.groupby("Year")["Sales"].sum().pct_change().dropna()
    text = (
        f"**Insight:** sales peak in {monthly.idxmax():%B %Y} (${monthly.max():,.0f}). "
        f"November and December bring {q4_share:.0%} of all sales, against 17% "
        "if demand were evenly spread across the year."
    )
    if not growth.empty:
        text += f" The strongest year-on-year growth was in {growth.idxmax()} ({growth.max():+.0%})."
    return text


def category_insight(df: pd.DataFrame) -> str:
    """Markdown summary of category and sub-category concentration."""
    total = df["Sales"].sum()
    sub = df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False)
    cat = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
    return (
        f"**Insight:** {cat.index[0]} is the largest category at {cat.iloc[0] / total:.0%} of sales. "
        f"{sub.index[0]} leads all sub-categories with ${sub.iloc[0]:,.0f}, "
        f"and the top three sub-categories together make up {sub.head(3).sum() / total:.0%} of revenue."
    )


def map_insight(df: pd.DataFrame) -> str:
    """Markdown summary of geographic concentration."""
    total = df["Sales"].sum()
    states = df.groupby("State")["Sales"].sum().sort_values(ascending=False)
    return (
        f"**Insight:** {states.index[0]} is the top state with {states.iloc[0] / total:.0%} of sales. "
        f"The five largest states contribute {states.head(5).sum() / total:.0%} of revenue "
        f"across {len(states)} states in total."
    )
