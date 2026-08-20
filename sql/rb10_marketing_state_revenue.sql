-- RB-10, Requester: Marketing
-- "Where are our customers? GMV, orders, and AOV by state - top 10."
WITH order_revenue AS (
    SELECT order_id, SUM(price) AS gmv FROM order_items GROUP BY order_id
)
SELECT
    c.customer_state,
    COUNT(*)                                   AS orders,
    ROUND(SUM(r.gmv) / 1000, 1)                AS gmv_thousands,
    ROUND(AVG(r.gmv), 2)                       AS aov,
    ROUND(100 * SUM(r.gmv) / SUM(SUM(r.gmv)) OVER (), 1) AS gmv_share_pct
FROM orders o
JOIN customers c     ON c.customer_id = o.customer_id
JOIN order_revenue r ON r.order_id = o.order_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_state
ORDER BY gmv_thousands DESC
LIMIT 10;
