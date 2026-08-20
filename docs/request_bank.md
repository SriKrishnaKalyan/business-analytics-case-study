# The Request Bank - 13 stakeholder questions, answered

How analyst work actually arrives: someone from Finance/Ops/CX/Marketing/
Product asks a question in business language, and you turn it into SQL and an
answer they can act on. Every query lives in `sql/rb*.sql` (runnable via
`python src/04_run_request_bank.py`); results export to
`exports/request_bank/`. Amounts are R$ (Brazilian reais), data 2017-01 ->
2018-08 unless noted.

---

## Finance

### RB-01, "Monthly revenue picture: GMV, orders, AOV, MoM growth"
`sql/rb01_finance_monthly_gmv.sql` - order-grain CTE, `LAG()` window.
**Answer:** GMV grew all through 2017, peaking at **R$988k in Nov-2017 (+52%
MoM - Black Friday)**, then plateaued around R$850-1,000k/month in 2018. AOV is
remarkably stable at **R$125-150** all period - growth came from *order volume*,
not bigger baskets. *Caveat:* delivered orders only; months trimmed to complete
ones.

### RB-02, "How do customers pay us?"
`sql/rb02_finance_payment_mix.sql` - share-of-total via window function.
**Answer:** **Credit card dominates: 78.3% of payment value, at an average of
3.5 installments** - installment credit is structural to Brazilian e-commerce,
not an edge case. Boleto (bank slip) is 17.9%; vouchers and debit are noise.
*Caveat:* excludes 3 `not_defined` rows.

### RB-03, "Why do our two revenue numbers disagree, and which do we report?" the grain-trap demo
`sql/rb03_finance_revenue_reconciliation.sql`
**Answer:** three totals, one lesson:
| Measure | Total |
|---|---|
| A - sum of order_items (price+freight) | **R$ 15,843,553** |
| B - sum of payments charged | **R$ 16,008,872** |
| C - WRONG: items ⋈ payments joined *before* aggregating | R$ 16,566,544 |

A vs B differ legitimately (~1%: vouchers, payment mechanics) - report **A for
merchandise GMV, B for cash collected**, and say which one you're quoting.
C is the silent killer: joining two child tables fans out rows and inflates
revenue by **R$723k out of thin air**. Rule: *aggregate each child table to
order grain first, then join.*

## Operations

### RB-04, "Delivery performance by month"
`sql/rb04_ops_delivery_performance.sql`
**Answer:** baseline is ~11-13 days to deliver with 3-5% late. Two stress
events stick out: **Nov-2017 (15.1 days, 14.3% late - Black Friday volume)**
and the serious one, **Feb-Mar 2018: 16-17 days and 16.0% -> 21.4% late** with
no matching volume spike. That anomaly gets the full root-cause treatment in
`notebooks/03_root_cause.ipynb`. *Caveat:* delivered orders only - undelivered
orders can't be "late" yet, so true customer pain is understated.

### RB-05, "Which seller regions drive late deliveries?"
`sql/rb05_ops_late_by_seller_state.sql` - DISTINCT order-seller grain, volume floor.
**Answer:** **Maranhão (MA) sellers are the outlier: 23.1% late** (17.6-day
average) - but only 389 orders. The volume problem is **São Paulo: 8.7% late on
68,635 orders** - nearly 6,000 late deliveries. Fix MA for rate, fix SP for
absolute impact; they're different conversations. *Caveat:* multi-seller orders
count once per seller state.

### RB-06, "Where is freight eating the price?"
`sql/rb06_ops_freight_ratio_category.sql`
**Answer:** **electronics tops the list - freight is 29.1% of item price**
(avg price R$58, freight R$17); furniture categories follow at 25-26%. Cheap,
bulky, or long-tail categories are where free-shipping promos would bleed
margin. *Caveat:* >=500 item lines per category.

## Customer Experience

### RB-07, "Quantify what late delivery does to reviews" the decision number
`sql/rb07_cx_reviews_vs_lateness.sql`
**Answer:** brutal and clean: on-time orders average **4.29 stars (6.6%
one-star)**; late orders average **2.57 stars (46.2% one-star)**. A late
delivery multiplies one-star probability by **7x**. This is the mechanism
behind the Feb-Mar 2018 score crash and the single strongest argument for
investing in delivery reliability.

### RB-08, "Best and worst categories by review score"
`sql/rb08_cx_category_review_scores.sql` - dual RANK() windows.
**Answer:** books lead (**4.45**); **office_furniture is the clear laggard
(3.49** on 1,263 reviews) - bulky freight-heavy items again (see RB-06: office
furniture is also #3 on freight ratio; the threads connect). *Caveat:* >=300
reviewed orders.

## Marketing

### RB-09, "Repeat-purchase rate and time between orders" the identity-trap demo
`sql/rb09_marketing_repeat_rate.sql`
**Answer:** computed on the *person* (`customer_unique_id`): **repeat rate is
just 3.06%** (2,924 of 95,560 customers; ~88 days between first and last
order). Computed naively on `customer_id` it's exactly **0%**, because that ID
is per-order - the query returns both counts (99,441 vs 96,096) as the
receipt. Strategic read: Olist is an **acquisition machine with almost no
retention** - loyalty economics barely exist here yet.

### RB-10, "GMV, orders, AOV by state"
`sql/rb10_marketing_state_revenue.sql`
**Answer:** **São Paulo alone is 38.3% of GMV** (SP+RJ+MG = 63%). Interesting
wrinkle: SP has the *lowest* AOV of the top-10 (R$125) while smaller northern/
northeastern states run R$140-152 - remote customers buy less often but
bigger. *Caveat:* customer state = billing location.

## Product

### RB-11, "How concentrated is the catalog? (Pareto)"
`sql/rb11_product_category_pareto.sql` - running cumulative share.
**Answer:** **17 of 71 categories (24%) produce 80% of revenue**; the top 5
(health_beauty, watches_gifts, bed_bath_table, sports_leisure,
computers_accessories) already cover 40%. Merchandising and quality efforts
have an obvious priority list. *Caveat:* uncategorized products (~1.5% of
lines) excluded.

### RB-12, "The order-status funnel"
`sql/rb12_product_order_funnel.sql`
**Answer:** healthy: **97.0% of orders reach delivered**; total leakage ~3%
(1.1% stuck in shipped, 0.63% canceled, 0.61% unavailable - the last one is a
catalog/stock problem, not logistics). *Caveat:* snapshot at extract date;
recent orders were still in flight.

### RB-13, "Do multi-item baskets matter?"
`sql/rb13_product_basket_size.sql`
**Answer:** barely: **90.1% of orders are single-item** (85.2% of revenue).
But basket size scales value well - 2-item orders average R$175 and 3+ items
R$302 vs R$130 for singles - so cross-sell is a *value* lever even though it's
currently a niche behavior. *Caveat:* items grain, cancelled orders included
(immaterial).

---

**SQL techniques used across the bank:** CTEs, window functions
(`LAG`, running `SUM`, `RANK`, share-of-total), aggregate-before-join
discipline (RB-03), identity resolution (RB-09), volume floors before
ranking (RB-05/06/08), and a caveat on every answer, because every real
answer has one.
