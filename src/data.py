from pathlib import Path

import pandas as pd

from .geo import STATE_CODES

REQUIRED = ["Order Date", "State", "Region", "Category", "Sub-Category", "Sales"]
DATE_FORMATS = ("%m/%d/%Y", "%d/%m/%Y")


def parse_dates(values: pd.Series) -> pd.Series:
    """Parse order dates, trying US format first, then day-first, then inference."""
    for fmt in DATE_FORMATS:
        try:
            return pd.to_datetime(values, format=fmt)
        except ValueError:
            continue
    return pd.to_datetime(values)


def load_sales(path: Path) -> pd.DataFrame:
    """Load the Superstore CSV and return cleaned rows with Year, Month and State Code."""
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}\n"
            "Download 'Sample - Superstore.csv' from Kaggle (vivek468/superstore-dataset-final) "
            "into data/, or set the SALES_DATA environment variable."
        )
    df = pd.read_csv(path, encoding="latin1")
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    df = df.drop_duplicates().dropna(subset=REQUIRED)
    df = df[df["Sales"] > 0].copy()
    df["Order Date"] = parse_dates(df["Order Date"].astype(str))
    df["Year"] = df["Order Date"].dt.year
    df["Month"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
    df["State Code"] = df["State"].map(STATE_CODES)
    return df.dropna(subset=["State Code"]).reset_index(drop=True)
