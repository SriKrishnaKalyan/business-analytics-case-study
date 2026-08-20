# Data Dictionary - MySQL warehouse `olist`

Loaded by `src/02_build_warehouse.py` from the raw Kaggle CSVs, with two
cleaning rules applied at load: reviews deduped to the **latest per order**;
English category names joined onto products. Everything else faithful  - 
analysis-time filters live in queries where they're auditable.

| Table | Grain (one row =) | Rows | Key columns / notes |
|-------|-------------------|------|---------------------|
| `orders` | one order | 99,441 | `order_status` (8 values), 5 lifecycle timestamps; delivery timestamps NULL for undelivered (structural, not errors) |
| `customers` | one order-customer link | 99,441 | `customer_id` is per-order; the PERSON is `customer_unique_id` (96,096 distinct) |
| `order_items` | one item line | 112,650 | `price`, `freight_value`; PK (`order_id`,`order_item_id`) |
| `order_payments` | one payment transaction | 103,886 | an order can have several (card + voucher); `payment_installments` |
| `order_reviews` | one order's latest review | 98,673 | deduped from 99,224; `review_score` 1-5; PK `order_id` |
| `products` | one product | 32,951 | `product_category_english` joined at load; ~1.5% uncategorized |
| `sellers` | one seller | 3,095 | `seller_state` for the ops geography |

**Not loaded:** `olist_geolocation_dataset.csv` (1M duplicate-heavy lat/long
rows; state-level geography suffices for every question asked - documented
scope decision).

**The three join rules every query follows**
1. Aggregate child tables (items, payments) to order grain **before** joining
   (else fan-out double-counts - see RB-03).
2. People = `customer_unique_id`, never `customer_id` (RB-09).
3. Delivery metrics filter `order_status = 'delivered'` (structural nulls).

**Key derived measures:** GMV = Σ`price` (items grain), late =
`delivered_customer_date > estimated_delivery_date`, handling = purchase ->
carrier, transit = carrier -> customer.

**Exports:** `exports/request_bank/rb*.csv` (13 query results),
`exports/category_performance.csv` (feeds Power BI + Excel).
