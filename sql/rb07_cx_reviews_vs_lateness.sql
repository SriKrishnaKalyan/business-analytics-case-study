-- RB-07, Requester: Customer Experience
-- "Everyone claims late deliveries tank our reviews. Quantify it."
-- The single most decision-relevant number in the case study.
SELECT
    CASE WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date
         THEN 'late' ELSE 'on_time' END            AS delivery_outcome,
    COUNT(*)                                       AS reviewed_orders,
    ROUND(AVG(r.review_score), 2)                  AS avg_score,
    ROUND(100 * AVG(r.review_score = 1), 1)        AS one_star_pct,
    ROUND(100 * AVG(r.review_score = 5), 1)        AS five_star_pct
FROM orders o
JOIN order_reviews r ON r.order_id = o.order_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
GROUP BY delivery_outcome;
