# Data-Quality Report (Olist warehouse, MySQL)

**26/26 checks passed.**

| Table | Column | Test | Violations | Result |
|-------|--------|------|-----------:|:------:|
| orders | (table) | row_count = 99441 (got 99441) | 0 | PASS |
| orders | order_id | not_null | 0 | PASS |
| orders | order_id | unique | 0 | PASS |
| orders | order_status | accepted_values [8 values] | 0 | PASS |
| orders | order_purchase_timestamp | not_null | 0 | PASS |
| customers | (table) | row_count = 99441 (got 99441) | 0 | PASS |
| customers | customer_id | not_null | 0 | PASS |
| customers | customer_id | unique | 0 | PASS |
| customers | customer_unique_id | not_null | 0 | PASS |
| customers | customer_state | not_null | 0 | PASS |
| order_items | (table) | row_count = 112650 (got 112650) | 0 | PASS |
| order_items | (table) | expression: price >= 0 | 0 | PASS |
| order_items | (table) | expression: freight_value >= 0 | 0 | PASS |
| order_items | order_id | not_null | 0 | PASS |
| order_payments | (table) | row_count = 103886 (got 103886) | 0 | PASS |
| order_payments | (table) | expression: payment_value >= 0 | 0 | PASS |
| order_reviews | (table) | row_count = 98673 (got 98673) | 0 | PASS |
| order_reviews | (table) | expression: review_score BETWEEN 1 AND 5 | 0 | PASS |
| order_reviews | order_id | not_null | 0 | PASS |
| order_reviews | order_id | unique | 0 | PASS |
| products | (table) | row_count = 32951 (got 32951) | 0 | PASS |
| products | product_id | not_null | 0 | PASS |
| products | product_id | unique | 0 | PASS |
| sellers | (table) | row_count = 3095 (got 3095) | 0 | PASS |
| sellers | seller_id | not_null | 0 | PASS |
| sellers | seller_id | unique | 0 | PASS |