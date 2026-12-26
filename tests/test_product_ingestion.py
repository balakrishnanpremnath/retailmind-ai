import sqlite3

import pytest

from retailmind.database import (
    PROJECT_ROOT,
    get_connection,
    initialize_database
)

from retailmind.product_ingestion import (
    extract_products,
    transform_products,
    load_products,
    ingest_products
)


CSV_PATH = PROJECT_ROOT / "examples" / "products.csv"


@pytest.fixture
def db_path(tmp_path):
    path = tmp_path / "test_ingestion.db"

    initialize_database(path)

    return path


def count_products(db_path):
    connection = get_connection(db_path)

    try:
        return connection.execute(
            "SELECT COUNT(*) FROM products"
        ).fetchone()[0]

    finally:
        connection.close()


def test_extract_products():
    products = extract_products(CSV_PATH)

    assert len(products) == 5


def test_extract_first_product():
    products = extract_products(CSV_PATH)

    assert products[0]["sku"] == "P001"


def test_transform_integer_values():
    products = extract_products(CSV_PATH)

    clean = transform_products(products)

    assert isinstance(clean[0]["unit_cost"], int)
    assert isinstance(clean[0]["pack_size"], int)


def test_normalize_sku():
    products = extract_products(CSV_PATH)

    products[0]["sku"] = " p001 "

    clean = transform_products(products)

    assert clean[0]["sku"] == "P001"


def test_invalid_unit_cost():
    products = extract_products(CSV_PATH)

    products[0]["unit_cost"] = "-100"

    with pytest.raises(ValueError):
        transform_products(products)


def test_missing_data_source():
    products = extract_products(CSV_PATH)

    products[0]["data_source"] = ""

    with pytest.raises(ValueError):
        transform_products(products)


def test_empty_dataset():
    with pytest.raises(ValueError):
        transform_products([])


def test_load_products(db_path):
    products = extract_products(CSV_PATH)

    clean = transform_products(products)

    inserted = load_products(clean, db_path)

    assert inserted == 5
    assert count_products(db_path) == 5


def test_complete_etl_pipeline(db_path):
    inserted = ingest_products(CSV_PATH, db_path)

    assert inserted == 5
    assert count_products(db_path) == 5


def test_duplicate_import(db_path):
    first_run = ingest_products(CSV_PATH, db_path)

    second_run = ingest_products(CSV_PATH, db_path)

    assert first_run == 5
    assert second_run == 0
    assert count_products(db_path) == 5


def test_transaction_rollback(db_path):
    products = extract_products(CSV_PATH)

    clean = transform_products(products)

    clean[3]["unit_cost"] = -100

    with pytest.raises(sqlite3.IntegrityError):
        load_products(clean, db_path)

    assert count_products(db_path) == 0

def test_update_existing_price(db_path):
    ingest_products(CSV_PATH, db_path)

    products = extract_products(CSV_PATH)
    clean = transform_products(products)

    clean[0]["selling_price"] = 380

    affected = load_products(clean, db_path)

    assert affected == 1
    assert count_products(db_path) == 5

    connection = get_connection(db_path)

    try:
        result = connection.execute(
            "SELECT selling_price FROM products WHERE sku = ?",
            ("P001",)
        ).fetchone()

        assert result["selling_price"] == 380

    finally:
        connection.close()


def test_insert_new_product(db_path):
    ingest_products(CSV_PATH, db_path)

    products = extract_products(CSV_PATH)
    clean = transform_products(products)

    new_product = clean[0].copy()
    new_product["sku"] = "P006"
    new_product["name"] = "Rice 2kg"

    affected = load_products([new_product], db_path)

    assert affected == 1
    assert count_products(db_path) == 6


def test_repeated_import_is_idempotent(db_path):
    ingest_products(CSV_PATH, db_path)

    for _ in range(3):
        affected = ingest_products(CSV_PATH, db_path)
        assert affected == 0

    assert count_products(db_path) == 5