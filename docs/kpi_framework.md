# KPI Framework - defined BEFORE charting

The analyst discipline the dashboard is built on: agree what we measure, at
what grain, and why - then chart. (Charting first and back-fitting definitions
is how dashboards end up decorating instead of deciding.)

**North Star: monthly delivered GMV** - the marketplace exists to move
merchandise; `delivered` is the only status where value is real.

| KPI | Formula (grain) | Why it matters | Owner | Watch-out |
|-----|-----------------|----------------|-------|-----------|
| GMV | Σ item price, delivered orders (month) | the business | CFO | items grain, NOT payments (RB-03) |
| Orders | count delivered orders (month) | volume engine | COO | - |
| AOV | GMV / orders (month) | basket health | CMO | stable R$125-150 here; growth is volume-driven |
| MoM GMV growth | LAG window (month) | trajectory | CFO | seasonality: Nov spike |
| Late-delivery rate | % delivered after estimate (month) | the review-score driver | COO | **the leading indicator** - moves weeks before scores |
| Avg days to deliver | purchase -> customer door (month) | customer promise | COO | decompose handling vs transit when it moves |
| Avg review score | mean latest-review score (month) | brand/conversion | CX | lags lateness; 1.7-star late penalty |
| 1-star share | % reviews = 1 (month) | the anger metric | CX | 6.6% on-time vs 46% late |
| Repeat-customer rate | % `customer_unique_id` with >1 order | retention reality | CMO | 3.06% - use the RIGHT id (RB-09) |
| Cancellation + unavailable rate | % of orders (month) | funnel leakage | COO | `unavailable` = catalog problem, not logistics |

**Hierarchy for the dashboard:** page 1 = North Star + finance KPIs, page 2 =
delivery ops (the operational drivers), page 3 = customer outcomes (the
consequences). Left to right: cause -> effect.
