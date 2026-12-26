from decimal import Decimal

import pytest

from retailmind.financial_analytics import (
    calculate_gross_profit,
    calculate_gross_margin,
    calculate_markup,
    calculate_revenue,
    calculate_total_cost_of_goods_sold,
    calculate_total_gross_profit
)

def test_gross_margin():
    assert calculate_gross_margin(1000, 800) == Decimal("20.00")


def test_markup():
    assert calculate_markup(1000, 800) == Decimal("25.00")


def test_gross_margin_rounding():
    assert calculate_gross_margin(350, 300) == Decimal("14.29")


def test_markup_rounding():
    assert calculate_markup(1250, 1100) == Decimal("13.64")


def test_zero_gross_margin():
    assert calculate_gross_margin(500, 500) == Decimal("0.00")


def test_zero_markup():
    assert calculate_markup(500, 500) == Decimal("0.00")


def test_negative_gross_margin():
    assert calculate_gross_margin(400, 500) == Decimal("-25.00")


def test_negative_markup():
    assert calculate_markup(400, 500) == Decimal("-20.00")


def test_gross_margin_zero_selling_price():
    with pytest.raises(ValueError):
        calculate_gross_margin(0, 500)


def test_markup_zero_unit_cost():
    with pytest.raises(ValueError):
        calculate_markup(500, 0)

def test_positive_gross_profit():
    assert calculate_gross_profit(1000, 800) == 200


def test_zero_gross_profit():
    assert calculate_gross_profit(500, 500) == 0


def test_negative_gross_profit():
    assert calculate_gross_profit(400, 500) == -100


def test_invalid_selling_price():
    with pytest.raises(ValueError):
        calculate_gross_profit(0, 500)


def test_invalid_unit_cost():
    with pytest.raises(ValueError):
        calculate_gross_profit(500, -100)

def test_revenue():
    assert calculate_revenue(450, 100) == 45000


def test_cost_of_goods_sold():
    assert calculate_total_cost_of_goods_sold(300, 100) == 30000


def test_total_gross_profit():
    assert calculate_total_gross_profit(450, 300, 100) == 15000


def test_zero_sales_revenue():
    assert calculate_revenue(450, 0) == 0


def test_zero_sales_gross_profit():
    assert calculate_total_gross_profit(450, 300, 0) == 0


def test_total_loss():
    assert calculate_total_gross_profit(300, 400, 10) == -1000


def test_negative_units_sold():
    with pytest.raises(ValueError):
        calculate_revenue(450, -10)


def test_decimal_units_sold():
    with pytest.raises(ValueError):
        calculate_revenue(450, 2.5)


def test_invalid_revenue_price():
    with pytest.raises(ValueError):
        calculate_revenue(-450, 100)


def test_invalid_cogs_unit_cost():
    with pytest.raises(ValueError):
        calculate_total_cost_of_goods_sold(0, 100)