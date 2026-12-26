from decimal import Decimal, ROUND_HALF_UP


def calculate_gross_profit(selling_price, unit_cost):
    """Calculate gross profit per unit in LKR."""

    if selling_price <= 0:
        raise ValueError("Selling price must be positive")

    if unit_cost <= 0:
        raise ValueError("Unit cost must be positive")

    return selling_price - unit_cost


def calculate_gross_margin(selling_price, unit_cost):
    """Calculate gross margin percentage."""

    profit = calculate_gross_profit(selling_price, unit_cost)

    margin = Decimal(profit) / Decimal(selling_price) * 100

    return margin.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )


def calculate_markup(selling_price, unit_cost):
    """Calculate markup percentage."""

    profit = calculate_gross_profit(selling_price, unit_cost)

    markup = Decimal(profit) / Decimal(unit_cost) * 100

    return markup.quantize(
        Decimal("0.01"),
        rounding=ROUND_HALF_UP
    )