-- RB-01, Requester: Finance
-- "Give me the monthly revenue picture: GMV, orders, average order value,
--  and month-over-month growth."
-- Techniques: order-grain aggregation BEFORE joining (the fan-out rule),
--             LAG() window for MoM growth, complete months only.
WITH order_revenue AS (
    SELECT order_id, SUM(price) AS gmv, SUM(freight_value) AS freight
    FROM order_items
    GROUP BY order_id
),
monthly AS (
    SELECT
        DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS month,
        COUNT(*)                    AS orders,
        ROUND(SUM(r.gmv), 2)        AS gmv,
        ROUND(SUM(r.gmv) / COUNT(*), 2) AS aov
    FROM orders o
    JOIN order_revenue r ON r.order_id = o.order_id
    WHERE o.order_status = 'delivered'
      AND o.order_purchase_timestamp >= '2017-01-01'
      AND o.order_purchase_timestamp <  '2018-09-01'
    GROUP BY month
)
SELECT
    month, orders, gmv, aov,
    ROUND(100 * (gmv - LAG(gmv) OVER (ORDER BY month))
              / LAG(gmv) OVER (ORDER BY month), 1) AS gmv_mom_pct
FROM monthly
ORDER BY month;
