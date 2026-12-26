import csv
import sqlite3

from retailmind.database import (
    DATABASE_PATH,
    PROJECT_ROOT,
    get_connection,
    initialize_database
)

from retailmind.product_validation import validate_products


def extract_products(file_path):
    """Read product records from CSV."""

    with open(
        file_path,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:
        return list(csv.DictReader(file))


def transform_products(products):
    """Validate and transform product records."""

    errors = validate_products(products)

    if errors:
        raise ValueError("\n".join(errors))

    transformed = []

    for product in products:
        source = (product.get("data_source") or "").strip()

        if not source:
            raise ValueError("Data source is required")

        transformed.append({
            "sku": product["sku"].strip().upper(),
            "name": product["name"].strip(),
            "category": product["category"].strip(),
            "selling_price": int(product["selling_price"]),
            "unit_cost": int(product["unit_cost"]),
            "pack_size": int(product["pack_size"]),
            "lead_days": int(product["lead_days"]),
            "data_source": source
        })

    return transformed


def load_products(products, db_path=DATABASE_PATH):
    """Insert validated products into SQLite."""

    connection = get_connection(db_path)

    try:
        connection.execute("BEGIN")

        connection.executemany(
            """
            INSERT INTO products (
                sku,
                name,
                category,
                selling_price,
                unit_cost,
                pack_size,
                lead_days,
                data_source
            )
            VALUES (
                :sku,
                :name,
                :category,
                :selling_price,
                :unit_cost,
                :pack_size,
                :lead_days,
                :data_source
            )
            """,
            products
        )

        connection.commit()

        return len(products)

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()


def ingest_products(file_path, db_path=DATABASE_PATH):
    """Execute the complete product ingestion pipeline."""

    raw_products = extract_products(file_path)

    clean_products = transform_products(raw_products)

    initialize_database(db_path)

    return load_products(clean_products, db_path)


if __name__ == "__main__":
    input_path = PROJECT_ROOT / "examples" / "products.csv"

    print("RetailMind AI - Product ETL Pipeline")

    inserted = ingest_products(input_path)

    print(f"Products inserted: {inserted}")
    print("ETL pipeline completed successfully.")