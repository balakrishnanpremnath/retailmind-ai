from decimal import Decimal

import pytest

from analysis.sql_analytics import (
    run_product_analytics,
    run_category_analytics
)

from retailmind.database import PROJECT_ROOT

from retailmind.product_ingestion import (
    ingest_products,
    load_products
)

from retailmind.financial_analytics import (
    calculate_gross_profit,
    calculate_gross_margin,
    calculate_markup
)


@pytest.fixture
def analytics_db(tmp_path):
    db_path = tmp_path / "analytics_test.db"

    csv_path = PROJECT_ROOT / "examples" / "products.csv"

    ingest_products(csv_path, db_path)

    return db_path


def test_sql_product_count(analytics_db):
    df = run_product_analytics(analytics_db)

    assert len(df) == 5


def test_sql_category_count(analytics_db):
    df = run_category_analytics(analytics_db)

    assert len(df) == 5


def test_gross_profit_reconciliation(analytics_db):
    df = run_product_analytics(analytics_db)

    for row in df.itertuples(index=False):
        expected = calculate_gross_profit(
            row.selling_price,
            row.unit_cost
        )

        assert row.gross_profit == expected


def test_margin_reconciliation(analytics_db):
    df = run_product_analytics(analytics_db)

    for row in df.itertuples(index=False):
        expected = calculate_gross_margin(
            row.selling_price,
            row.unit_cost
        )

        assert Decimal(str(row.gross_margin_pct)) == expected


def test_markup_reconciliation(analytics_db):
    df = run_product_analytics(analytics_db)

    for row in df.itertuples(index=False):
        expected = calculate_markup(
            row.selling_price,
            row.unit_cost
        )

        assert Decimal(str(row.markup_pct)) == expected


def test_highest_margin_product(analytics_db):
    df = run_product_analytics(analytics_db)

    assert df.iloc[0]["sku"] == "P005"


def test_profitability_status(analytics_db):
    df = run_product_analytics(analytics_db)

    assert (df["profitability_status"] == "Profitable").all()


def test_category_product_total(analytics_db):
    df = run_category_analytics(analytics_db)

    assert df["total_products"].sum() == 5


def test_average_product_margin(analytics_db):
    df = run_product_analytics(analytics_db)

    average = round(df["gross_margin_pct"].mean(), 2)

    assert average == pytest.approx(16.93)


def test_category_aggregation(analytics_db):
    product = {
        "sku": "P006",
        "name": "Chips",
        "category": "Snacks",
        "selling_price": 300,
        "unit_cost": 240,
        "pack_size": 10,
        "lead_days": 4,
        "data_source": "Simulated data"
    }

    load_products([product], analytics_db)

    df = run_category_analytics(analytics_db)

    snacks = df.loc[df["category"] == "Snacks"].iloc[0]

    assert snacks["total_products"] == 2
    assert snacks["avg_selling_price"] == 250
    assert snacks["avg_gross_profit"] == 55
    assert snacks["avg_margin_pct"] == 22.5
    assert snacks["avg_lead_days"] == 3