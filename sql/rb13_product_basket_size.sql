-- RB-13, Requester: Product
-- "Do multi-item baskets matter? Share of orders and revenue by basket size."
WITH baskets AS (
    SELECT order_id,
           COUNT(*)   AS items_in_order,
           SUM(price) AS gmv
    FROM order_items
    GROUP BY order_id
)
SELECT
    CASE WHEN items_in_order = 1 THEN '1 item'
         WHEN items_in_order = 2 THEN '2 items'
         ELSE '3+ items' END                      AS basket_size,
    COUNT(*)                                      AS orders,
    ROUND(100 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS order_share_pct,
    ROUND(100 * SUM(gmv) / SUM(SUM(gmv)) OVER (), 1) AS revenue_share_pct,
    ROUND(AVG(gmv), 2)                            AS avg_order_value
FROM baskets
GROUP BY basket_size
ORDER BY MIN(items_in_order);
