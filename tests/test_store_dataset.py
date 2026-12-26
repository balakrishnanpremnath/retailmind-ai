from pathlib import Path

import pandas as pd
import pytest


DATA_PATH = Path(
    "data/private/freshretailnet/selected/store_108.parquet"
)


@pytest.fixture(scope="module")
def store_data():
    if not DATA_PATH.exists():
        pytest.skip("Local store dataset is unavailable")

    return pd.read_parquet(DATA_PATH)


def test_store_id(store_data):
    assert set(store_data["store_id"]) == {108}


def test_product_count(store_data):
    assert store_data["product_id"].nunique() == 30


def test_total_records(store_data):
    assert len(store_data) == 2700


def test_column_count(store_data):
    assert len(store_data.columns) == 19


def test_date_range(store_data):
    assert store_data["dt"].min() == "2024-03-28"
    assert store_data["dt"].max() == "2024-06-25"


def test_unique_dates(store_data):
    assert store_data["dt"].nunique() == 90


def test_no_duplicate_records(store_data):
    duplicates = store_data.duplicated(
        subset=["store_id", "product_id", "dt"]
    )

    assert not duplicates.any()


def test_complete_product_history(store_data):
    product_days = store_data.groupby(
        "product_id"
    )["dt"].nunique()

    assert (product_days == 90).all()


def test_non_negative_sales(store_data):
    assert (store_data["sale_amount"] >= 0).all()


def test_valid_stockout_hours(store_data):
    assert store_data[
        "stock_hour6_22_cnt"
    ].between(0, 16).all()


def test_selection_cutoff(store_data):
    initial_data = store_data.loc[
        store_data["dt"] <= "2024-05-22"
    ]

    assert len(initial_data) == 1680


def test_validation_period(store_data):
    validation_data = store_data.loc[
        store_data["dt"] > "2024-05-22"
    ]

    assert len(validation_data) == 1020