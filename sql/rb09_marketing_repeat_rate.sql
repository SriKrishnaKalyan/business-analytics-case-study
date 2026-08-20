-- RB-09, Requester: Marketing
-- "What's our repeat-purchase rate, and how fast do returners come back?"
-- THE IDENTITY-TRAP DEMO: computed on customer_id (one per order) the repeat
-- rate is exactly 0%. The person is customer_unique_id.
WITH person_orders AS (
    SELECT
        c.customer_unique_id,
        COUNT(DISTINCT o.order_id) AS orders_cnt,
        DATEDIFF(MAX(o.order_purchase_timestamp),
                 MIN(o.order_purchase_timestamp)) AS days_first_to_last
    FROM orders o
    JOIN customers c ON c.customer_id = o.customer_id
    WHERE o.order_status <> 'canceled'
    GROUP BY c.customer_unique_id
)
SELECT
    COUNT(*)                                          AS customers,
    SUM(orders_cnt > 1)                               AS repeat_customers,
    ROUND(100 * AVG(orders_cnt > 1), 2)               AS repeat_rate_pct,
    ROUND(AVG(CASE WHEN orders_cnt > 1
                   THEN days_first_to_last END), 0)   AS avg_days_first_to_last,
    (SELECT COUNT(DISTINCT customer_id) FROM customers) AS naive_customer_id_count,
    (SELECT COUNT(DISTINCT customer_unique_id) FROM customers) AS real_person_count
FROM person_orders;
