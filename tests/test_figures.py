from src.data import load_sales
from src.figures import category_bars, sales_trend, state_map
from src.insights import category_insight, map_insight, trend_insight


def test_figures_are_interactive_and_animated(sales_csv):
    df = load_sales(sales_csv)
    assert sales_trend(df).layout.updatemenus
    assert len(category_bars(df).frames) == df["Year"].nunique()
    assert len(state_map(df).frames) == df["Year"].nunique()


def test_insights_return_markdown(sales_csv):
    df = load_sales(sales_csv)
    for fn in (trend_insight, category_insight, map_insight):
        assert fn(df).startswith("**Insight:**")
