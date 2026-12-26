import pandas as pd

from retailmind.database import (
    PROJECT_ROOT,
    DATABASE_PATH,
    get_connection
)


def run_query(sql_file, db_path=DATABASE_PATH):
    sql_path = PROJECT_ROOT / "sql" / sql_file

    query = sql_path.read_text(
        encoding="utf-8-sig"
    )

    connection = get_connection(db_path)

    try:
        return pd.read_sql_query(query, connection)

    finally:
        connection.close()


def run_product_analytics(db_path=DATABASE_PATH):
    return run_query("product_analytics.sql", db_path)


def run_category_analytics(db_path=DATABASE_PATH):
    return run_query("category_analytics.sql", db_path)


if __name__ == "__main__":

    df = run_product_analytics()

    print("=" * 70)
    print("RetailMind AI - SQL Product Analytics")
    print("=" * 70)

    print(df.to_string(index=False))

    print("\nTotal Products:", len(df))

    print(
        "Average Product Margin:",
        round(df["gross_margin_pct"].mean(), 2),
        "%"
    )

    print(
        "Loss-Making Products:",
        (df["profitability_status"] == "Loss-making").sum()
    )

    category_df = run_category_analytics()

    print("\n" + "=" * 70)
    print("RetailMind AI - Category Analytics")
    print("=" * 70)

    print(category_df.to_string(index=False))

    print(
        "\nTotal Categories:",
        category_df["category"].nunique()
    )