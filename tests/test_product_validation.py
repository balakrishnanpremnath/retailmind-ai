import csv

from retailmind.product_validation import (
    validate_product,
    detect_duplicate_skus,
    validate_products
)


def sample_product():
    return {
        "sku": "P001",
        "name": "Rice",
        "category": "Grains",
        "selling_price": 350,
        "unit_cost": 300,
        "pack_size": 10,
        "lead_days": 3
    }


def test_valid_product():
    assert validate_product(sample_product()) == []


def test_missing_sku():
    product = sample_product()
    product["sku"] = ""

    assert "SKU is required" in validate_product(product)


def test_negative_selling_price():
    product = sample_product()
    product["selling_price"] = -350

    assert "selling_price must be at least 1" in validate_product(product)


def test_zero_unit_cost():
    product = sample_product()
    product["unit_cost"] = 0

    assert "unit_cost must be at least 1" in validate_product(product)


def test_invalid_pack_size():
    product = sample_product()
    product["pack_size"] = "ABC"

    assert "pack_size must be a valid integer" in validate_product(product)


def test_negative_lead_days():
    product = sample_product()
    product["lead_days"] = -2

    assert "lead_days must be at least 0" in validate_product(product)


def test_same_day_delivery():
    product = sample_product()
    product["lead_days"] = 0

    assert validate_product(product) == []

def test_unique_skus():
    products = [
        {"sku": "P001"},
        {"sku": "P002"},
        {"sku": "P003"}
    ]

    assert detect_duplicate_skus(products) == []


def test_duplicate_sku():
    products = [
        {"sku": "P001"},
        {"sku": "P002"},
        {"sku": "P001"}
    ]

    assert detect_duplicate_skus(products) == [
        {"row": 4, "sku": "P001"}
    ]


def test_case_insensitive_duplicate():
    products = [
        {"sku": "P001"},
        {"sku": "p001"}
    ]

    assert detect_duplicate_skus(products) == [
        {"row": 3, "sku": "P001"}
    ]


def test_whitespace_duplicate():
    products = [
        {"sku": "P001"},
        {"sku": " P001 "}
    ]

    assert detect_duplicate_skus(products) == [
        {"row": 3, "sku": "P001"}
    ]

def test_valid_product_dataset():
    products = [sample_product()]

    assert validate_products(products) == []


def test_empty_product_dataset():
    assert validate_products([]) == [
        "Product dataset is empty"
    ]


def test_dataset_with_multiple_errors():
    product1 = sample_product()
    product2 = sample_product()

    product2["unit_cost"] = -100

    errors = validate_products([product1, product2])

    assert "Row 3: unit_cost must be at least 1" in errors
    assert "Row 3: Duplicate SKU P001" in errors


def test_sample_products_csv():
    with open(
        "examples/products.csv",
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:
        products = list(csv.DictReader(file))

    assert len(products) == 5
    assert validate_products(products) == []