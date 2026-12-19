import numpy as np
import pandas as pd
import pytest


@pytest.fixture
def sales_csv(tmp_path):
    rng = np.random.default_rng(0)
    n = 400
    dates = pd.to_datetime("2014-01-01") + pd.to_timedelta(rng.integers(0, 1460, n), unit="D")
    df = pd.DataFrame({
        "Order Date": dates.strftime("%m/%d/%Y"),
        "State": rng.choice(["California", "Texas", "New York", "Ohio"], n),
        "Region": rng.choice(["West", "Central", "East"], n),
        "Category": rng.choice(["Furniture", "Technology", "Office Supplies"], n),
        "Sub-Category": rng.choice(["Chairs", "Phones", "Paper", "Binders"], n),
        "Sales": rng.uniform(5, 900, n).round(2),
    })
    path = tmp_path / "sales.csv"
    df.to_csv(path, index=False, encoding="latin1")
    return path
