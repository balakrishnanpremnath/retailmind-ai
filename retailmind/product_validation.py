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