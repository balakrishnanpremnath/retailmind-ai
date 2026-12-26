from decimal import Decimal

import pandas as pd
import pytest

from retailmind.profitability_report import (
    generate_profitability_report
)


@pytest.fixture
def report():
    return generate_profitability_report(
        "examples/products.csv"
    )


def test_report_dataframe(report):
    assert isinstance(report, pd.DataFrame)


def test_report_product_count(report):
    assert len(report) == 5


def test_report_column_count(report):
    assert len(report.columns) == 9


def test_report_unique_skus(report):
    assert report["SKU"].is_unique


def test_report_no_missing_values(report):
    assert not report.isna().any().any()


def test_rice_gross_profit(report):
    rice = report.loc[report["SKU"] == "P001"].iloc[0]

    assert rice["Gross Profit per Unit (LKR)"] == 50


def test_milk_powder_margin(report):
    milk = report.loc[report["SKU"] == "P004"].iloc[0]

    assert milk["Gross Margin (%)"] == Decimal("12.00")


def test_biscuit_markup(report):
    biscuits = report.loc[report["SKU"] == "P005"].iloc[0]

    assert biscuits["Markup (%)"] == Decimal("33.33")


def test_simulated_data_label(report):
    assert (report["Data Source"] == "Simulated data").all()


def test_invalid_product_report(tmp_path):
    file_path = tmp_path / "invalid_products.csv"

    file_path.write_text(
        "sku,name,category,selling_price,unit_cost,"
        "pack_size,lead_days,data_source\n"
        "P001,Rice,Grains,350,-300,10,3,Simulated data\n",
        encoding="utf-8"
    )

    with pytest.raises(ValueError, match="unit_cost"):
        generate_profitability_report(file_path)