from retailmind.profitability_report import (
    generate_profitability_report
)


def rank_by_margin(report):
    """Rank products by gross margin."""

    return report.sort_values(
        by=["Gross Margin (%)", "SKU"],
        ascending=[False, True]
    ).reset_index(drop=True)


def rank_by_profit(report):
    """Rank products by gross profit per unit."""

    return report.sort_values(
        by=["Gross Profit per Unit (LKR)", "SKU"],
        ascending=[False, True]
    ).reset_index(drop=True)


def identify_loss_making_products(report):
    """Identify products with negative gross profit."""

    return report.loc[
        report["Gross Profit per Unit (LKR)"] < 0
    ].copy()


if __name__ == "__main__":
    report = generate_profitability_report(
        "examples/products.csv"
    )

    margin_ranking = rank_by_margin(report)
    profit_ranking = rank_by_profit(report)
    loss_products = identify_loss_making_products(report)

    print("RetailMind AI - Product Ranking")
    print("Data Source: Simulated data")

    print("\nHighest Gross Margin")
    print(
        margin_ranking[
            ["Product", "Gross Margin (%)"]
        ].to_string(index=False)
    )

    print("\nHighest Gross Profit Per Unit")
    print(
        profit_ranking[
            ["Product", "Gross Profit per Unit (LKR)"]
        ].to_string(index=False)
    )

    print("\nLoss-Making Products")
    print("Total:", len(loss_products))