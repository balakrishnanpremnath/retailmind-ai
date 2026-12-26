SELECT
    sku,
    name,
    category,
    unit_cost,
    selling_price,

    selling_price - unit_cost AS gross_profit,

    ROUND(
        (selling_price - unit_cost) * 100.0
        / selling_price,
        2
    ) AS gross_margin_pct,

    ROUND(
        (selling_price - unit_cost) * 100.0
        / unit_cost,
        2
    ) AS markup_pct,

    CASE
        WHEN selling_price > unit_cost THEN 'Profitable'
        WHEN selling_price = unit_cost THEN 'Break-even'
        ELSE 'Loss-making'
    END AS profitability_status,

    data_source

FROM products

ORDER BY gross_margin_pct DESC, sku ASC;