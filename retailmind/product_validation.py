def validate_product(product):
    errors = []

    # Text validation
    for field in ["sku", "name", "category"]:
        value = product.get(field)

        if not isinstance(value, str) or not value.strip():
            label = {
                "sku": "SKU",
                "name": "Product name",
                "category": "Category"
            }[field]

            errors.append(f"{label} is required")

    # Numerical validation
    numeric_rules = {
        "selling_price": 1,
        "unit_cost": 1,
        "pack_size": 1,
        "lead_days": 0
    }

    for field, minimum in numeric_rules.items():
        try:
            value = int(str(product.get(field, "")).strip())

            if value < minimum:
                errors.append(
                    f"{field} must be at least {minimum}"
                )

        except ValueError:
            errors.append(
                f"{field} must be a valid integer"
            )

    return errors

def detect_duplicate_skus(products):
    seen = set()
    duplicates = []

    for row_number, product in enumerate(products, start=2):
        sku = product.get("sku")

        if not isinstance(sku, str) or not sku.strip():
            continue

        sku = sku.strip().upper()

        if sku in seen:
            duplicates.append({
                "row": row_number,
                "sku": sku
            })

        else:
            seen.add(sku)

    return duplicates

def validate_products(products):
    errors = []

    if not products:
        return ["Product dataset is empty"]

    for row_number, product in enumerate(products, start=2):
        product_errors = validate_product(product)

        for error in product_errors:
            errors.append(f"Row {row_number}: {error}")

    duplicates = detect_duplicate_skus(products)

    for duplicate in duplicates:
        errors.append(
            f"Row {duplicate['row']}: "
            f"Duplicate SKU {duplicate['sku']}"
        )

    return errors