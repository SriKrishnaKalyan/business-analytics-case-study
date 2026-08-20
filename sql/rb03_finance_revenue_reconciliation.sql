-- RB-03, Requester: Finance (and every future analyst who joins this team)
-- "Why do the 'items' revenue number and the 'payments' revenue number
--  disagree? Which one do we report?"
-- The grain trap in one query: three totals - items-grain, payments-grain,
-- and the WRONG number you get by joining items x payments before aggregating
-- (fan-out double-counting inflates revenue).
WITH items_total AS (
    SELECT ROUND(SUM(price + freight_value), 2) AS v FROM order_items
),
payments_total AS (
    SELECT ROUND(SUM(payment_value), 2) AS v FROM order_payments
),
naive_join_total AS (
    -- WRONG on purpose: items x payments fans out (2 items x 2 payments = 4 rows)
    SELECT ROUND(SUM(i.price + i.freight_value), 2) AS v
    FROM order_items i
    JOIN order_payments p ON p.order_id = i.order_id
)
SELECT 'A: order_items (price + freight)'      AS measure, v AS total_brl FROM items_total
UNION ALL
SELECT 'B: order_payments (amount charged)',        v FROM payments_total
UNION ALL
SELECT 'C: WRONG - items joined to payments first', v FROM naive_join_total;
