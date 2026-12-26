from retailmind.product_validation import validate_product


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