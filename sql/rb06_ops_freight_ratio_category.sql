-- RB-06, Requester: Operations
-- "Where is freight eating the price? Categories where shipping cost is the
--  biggest share of what the customer pays."
SELECT
    p.product_category_english                    AS category,
    COUNT(*)                                      AS item_lines,
    ROUND(AVG(i.price), 2)                        AS avg_price,
    ROUND(AVG(i.freight_value), 2)                AS avg_freight,
    ROUND(100 * SUM(i.freight_value) / SUM(i.price), 1) AS freight_pct_of_price
FROM order_items i
JOIN products p ON p.product_id = i.product_id
WHERE p.product_category_english IS NOT NULL
GROUP BY p.product_category_english
HAVING COUNT(*) >= 500
ORDER BY freight_pct_of_price DESC
LIMIT 10;
