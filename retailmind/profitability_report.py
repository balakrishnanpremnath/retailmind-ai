import csv
from pathlib import Path

import pandas as pd

from retailmind.product_validation import validate_products

from retailmind.financial_analytics import (
    calculate_gross_profit,
    calculate_gross_margin,
    calculate_markup
)


def generate_profitability_report(file_path):
    """Generate a product-level profitability report."""

    with open(
        file_path,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:
        products = list(csv.DictReader(file))

    errors = validate_products(products)

    if errors:
        raise ValueError("\n".join(errors))

    report = []

    for product in products:
        selling_price = int(product["selling_price"])
        unit_cost = int(product["unit_cost"])

        profit = calculate_gross_profit(
            selling_price, unit_cost
        )

        margin = calculate_gross_margin(
            selling_price, unit_cost
        )

        markup = calculate_markup(
            selling_price, unit_cost
        )

        report.append({
            "SKU": product["sku"],
            "Product": product["name"],
            "Category": product["category"],
            "Unit Cost (LKR)": unit_cost,
            "Selling Price (LKR)": selling_price,
            "Gross Profit per Unit (LKR)": profit,
            "Gross Margin (%)": margin,
            "Markup (%)": markup,
            "Data Source": product["data_source"]
        })

    return pd.DataFrame(report)


if __name__ == "__main__":
    input_path = Path("examples/products.csv")

    output_path = Path("reports/product_profitability.csv")

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df = generate_profitability_report(input_path)

    print("=" * 70)
    print("RetailMind AI - Product Profitability Report")
    print("=" * 70)

    print(df.to_string(index=False))

    df.to_csv(output_path, index=False)

    print("\nReport exported successfully.")
    print("Saved to:", output_path)