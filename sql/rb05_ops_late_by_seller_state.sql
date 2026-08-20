-- RB-05, Requester: Operations
-- "Which seller regions drive our late deliveries? Rank states by late rate,
--  but only where we have enough volume to matter."
WITH order_seller AS (
    -- an order can have items from several sellers: take one seller state
    -- per order-seller pair, then judge lateness at that grain
    SELECT DISTINCT i.order_id, s.seller_state
    FROM order_items i
    JOIN sellers s ON s.seller_id = i.seller_id
)
SELECT
    os.seller_state,
    COUNT(*)                                            AS delivered_orders,
    ROUND(100 * AVG(o.order_delivered_customer_date >
                    o.order_estimated_delivery_date), 1) AS late_pct,
    ROUND(AVG(DATEDIFF(o.order_delivered_customer_date,
                       o.order_purchase_timestamp)), 1)  AS avg_days
FROM order_seller os
JOIN orders o ON o.order_id = os.order_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
GROUP BY os.seller_state
HAVING COUNT(*) >= 200          -- volume floor: no noise from 3-order states
ORDER BY late_pct DESC;
