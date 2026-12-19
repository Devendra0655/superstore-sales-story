import pytest

from src.data import load_sales


def test_load_sales_adds_derived_columns(sales_csv):
    df = load_sales(sales_csv)
    assert {"Year", "Month", "State Code"} <= set(df.columns)
    assert df["State Code"].isin(["CA", "TX", "NY", "OH"]).all()
    assert df["Year"].between(2014, 2017).all()


def test_load_sales_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_sales(tmp_path / "absent.csv")


def test_load_sales_missing_columns(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("a,b\n1,2\n")
    with pytest.raises(ValueError):
        load_sales(path)
