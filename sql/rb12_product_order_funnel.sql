-- RB-12, Requester: Product
-- "Show the order lifecycle funnel: how many orders reach each status, and
--  where's the leakage?"
SELECT
    order_status,
    COUNT(*)                                    AS orders,
    ROUND(100 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS share_pct
FROM orders
GROUP BY order_status
ORDER BY orders DESC;
