import pytest

from retailmind.profitability_report import (
    generate_profitability_report
)

from retailmind.product_ranking import (
    rank_by_margin,
    rank_by_profit,
    identify_loss_making_products
)


@pytest.fixture
def report():
    return generate_profitability_report(
        "examples/products.csv"
    )


def test_highest_margin(report):
    ranked = rank_by_margin(report)

    assert ranked.iloc[0]["SKU"] == "P005"


def test_lowest_margin(report):
    ranked = rank_by_margin(report)

    assert ranked.iloc[-1]["SKU"] == "P004"


def test_highest_profit(report):
    ranked = rank_by_profit(report)

    assert ranked.iloc[0]["SKU"] == "P004"


def test_margin_tie_breaking(report):
    ranked = rank_by_margin(report)

    assert ranked.iloc[1]["SKU"] == "P002"
    assert ranked.iloc[2]["SKU"] == "P003"


def test_no_loss_products(report):
    losses = identify_loss_making_products(report)

    assert losses.empty


def test_detect_loss_product(report):
    report.loc[0, "Gross Profit per Unit (LKR)"] = -50

    losses = identify_loss_making_products(report)

    assert len(losses) == 1
    assert losses.iloc[0]["SKU"] == "P001"


def test_zero_profit_is_not_loss(report):
    report.loc[0, "Gross Profit per Unit (LKR)"] = 0

    losses = identify_loss_making_products(report)

    assert losses.empty