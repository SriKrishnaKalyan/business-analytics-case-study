-- RB-02, Requester: Finance
-- "How do customers pay us? Share of each payment method and how heavily
--  they use installments."
SELECT
    payment_type,
    COUNT(*)                                              AS transactions,
    ROUND(SUM(payment_value), 2)                          AS total_value,
    ROUND(100 * SUM(payment_value) / SUM(SUM(payment_value)) OVER (), 1)
                                                          AS value_share_pct,
    ROUND(AVG(payment_installments), 1)                   AS avg_installments
FROM order_payments
WHERE payment_type <> 'not_defined'
GROUP BY payment_type
ORDER BY total_value DESC;
