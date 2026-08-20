-- RB-04, Requester: Operations
-- "Track delivery performance by month: how long do deliveries take, and
--  what share arrive later than the date we promised the customer?"
SELECT
    DATE_FORMAT(order_purchase_timestamp, '%Y-%m')             AS month,
    COUNT(*)                                                   AS delivered_orders,
    ROUND(AVG(DATEDIFF(order_delivered_customer_date,
                       order_purchase_timestamp)), 1)          AS avg_days_to_deliver,
    ROUND(100 * AVG(order_delivered_customer_date >
                    order_estimated_delivery_date), 1)         AS late_pct
FROM orders
WHERE order_status = 'delivered'
  AND order_delivered_customer_date IS NOT NULL
  AND order_purchase_timestamp >= '2017-01-01'
  AND order_purchase_timestamp <  '2018-09-01'
GROUP BY month
ORDER BY month;
