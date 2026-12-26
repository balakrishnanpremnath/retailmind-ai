import sqlite3

import pytest

from retailmind.database import (
    get_connection,
    initialize_database
)


@pytest.fixture
def db(tmp_path):
    db_path = tmp_path / "test.db"

    initialize_database(db_path)

    connection = get_connection(db_path)

    try:
        yield connection

    finally:
        connection.close()


def insert_product(connection, **changes):
    product = {
        "sku": "P001",
        "name": "Rice 1kg",
        "category": "Grains",
        "selling_price": 350,
        "unit_cost": 300,
        "pack_size": 10,
        "lead_days": 3,
        "data_source": "Simulated data"
    }

    product.update(changes)

    connection.execute(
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
        product
    )


def test_products_table_exists(db):
    result = db.execute(
        """
        SELECT name FROM sqlite_master
        WHERE type = 'table' AND name = 'products'
        """
    ).fetchone()

    assert result is not None


def test_foreign_keys_enabled(db):
    result = db.execute(
        "PRAGMA foreign_keys"
    ).fetchone()

    assert result[0] == 1


def test_insert_valid_product(db):
    insert_product(db)

    result = db.execute(
        "SELECT * FROM products"
    ).fetchone()

    assert result["sku"] == "P001"
    assert result["unit_cost"] == 300


def test_duplicate_sku(db):
    insert_product(db)

    with pytest.raises(sqlite3.IntegrityError):
        insert_product(db)


@pytest.mark.parametrize(
    "field,value",
    [
        ("sku", ""),
        ("sku", "p001"),
        ("name", ""),
        ("category", ""),
        ("selling_price", -100),
        ("unit_cost", 0),
        ("pack_size", 0),
        ("lead_days", -1)
    ]
)
def test_invalid_product_values(db, field, value):
    with pytest.raises(sqlite3.IntegrityError):
        insert_product(db, **{field: value})