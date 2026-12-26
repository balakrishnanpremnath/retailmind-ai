PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS products (
    sku TEXT PRIMARY KEY NOT NULL,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    selling_price INTEGER NOT NULL,
    unit_cost INTEGER NOT NULL,
    pack_size INTEGER NOT NULL,
    lead_days INTEGER NOT NULL,
    data_source TEXT NOT NULL,

    CHECK (length(trim(sku)) > 0),
    CHECK (sku = upper(trim(sku))),
    CHECK (length(trim(name)) > 0),
    CHECK (length(trim(category)) > 0),
    CHECK (selling_price > 0),
    CHECK (unit_cost > 0),
    CHECK (pack_size > 0),
    CHECK (lead_days >= 0),
    CHECK (length(trim(data_source)) > 0)
) STRICT;