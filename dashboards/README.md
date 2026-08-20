# Executive Dashboard (Power BI)

Three pages, ordered cause -> effect:

1. **Executive overview** - GMV, orders, AOV trend, geography, order funnel
2. **Delivery operations** - delivery days & late-rate by month (the Feb-Mar
   2018 incident is unmistakable), late rate by seller state
3. **Customers & categories** - review score vs delivery outcome (4.29 on-time
   vs 2.57 late), category scores, a revenue treemap, and a revenue-vs-score
   quadrant. office_furniture is the worst-scored category (3.49) but low
   volume; the quadrant flags bed_bath_table as the fix-first priority -
   highest revenue (R$1.0M) with a below-average 3.90 score.

Built from the pre-aggregated exports in `exports/` - transformations live in
versioned SQL (`sql/`), keeping the BI layer thin and auditable.

*Dashboard PDF export lands here; the .pbix is available on request.*
