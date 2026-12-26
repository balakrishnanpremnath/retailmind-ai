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
    """Insert new products and update changed products."""

    connection = get_connection(db_path)

    try:
        connection.execute("BEGIN")

        cursor = connection.executemany(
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

            ON CONFLICT(sku) DO UPDATE SET
                name = excluded.name,
                category = excluded.category,
                selling_price = excluded.selling_price,
                unit_cost = excluded.unit_cost,
                pack_size = excluded.pack_size,
                lead_days = excluded.lead_days,
                data_source = excluded.data_source

            WHERE products.name != excluded.name
               OR products.category != excluded.category
               OR products.selling_price != excluded.selling_price
               OR products.unit_cost != excluded.unit_cost
               OR products.pack_size != excluded.pack_size
               OR products.lead_days != excluded.lead_days
               OR products.data_source != excluded.data_source
            """,
            products
        )

        connection.commit()

        return cursor.rowcount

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

    affected_rows = ingest_products(input_path)

    print(f"Products inserted or updated: {affected_rows}")
    print("ETL pipeline completed successfully.")