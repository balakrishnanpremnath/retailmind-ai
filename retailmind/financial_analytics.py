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

def validate_units_sold(units_sold):
    """Validate the number of units sold."""

    if type(units_sold) is not int or units_sold < 0:
        raise ValueError(
            "Units sold must be a non-negative integer"
        )


def calculate_revenue(selling_price, units_sold):
    """Calculate total sales revenue in LKR."""

    validate_units_sold(units_sold)

    if selling_price <= 0:
        raise ValueError("Selling price must be positive")

    return selling_price * units_sold


def calculate_total_cost_of_goods_sold(unit_cost, units_sold):
    """Calculate the total cost of goods sold in LKR."""

    validate_units_sold(units_sold)

    if unit_cost <= 0:
        raise ValueError("Unit cost must be positive")

    return unit_cost * units_sold


def calculate_total_gross_profit(
    selling_price,
    unit_cost,
    units_sold
):
    """Calculate total gross profit in LKR."""

    revenue = calculate_revenue(
        selling_price, units_sold
    )

    cogs = calculate_total_cost_of_goods_sold(
        unit_cost, units_sold
    )

    return revenue - cogs