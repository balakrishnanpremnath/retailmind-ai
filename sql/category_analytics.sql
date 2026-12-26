SELECT
    category,
    data_source,

    COUNT(*) AS total_products,

    ROUND(AVG(unit_cost), 2)
        AS avg_unit_cost,

    ROUND(AVG(selling_price), 2)
        AS avg_selling_price,

    MIN(selling_price)
        AS min_selling_price,

    MAX(selling_price)
        AS max_selling_price,

    ROUND(
        AVG(selling_price - unit_cost),
        2
    ) AS avg_gross_profit,

    ROUND(
        AVG(
            (selling_price - unit_cost)
            * 100.0 / selling_price
        ),
        2
    ) AS avg_margin_pct,

    ROUND(AVG(lead_days), 2)
        AS avg_lead_days

FROM products

GROUP BY category, data_source

ORDER BY avg_margin_pct DESC, category ASC;