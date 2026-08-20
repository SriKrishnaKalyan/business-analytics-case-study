# Insights & Recommendations

Each finding is one query or notebook away; each ends in an action.

1. **Late delivery is the single biggest controllable driver of customer
   sentiment.** On-time = 4.29 stars (6.6% one-star); late = 2.57 (46.2%
   one-star). *(RB-07)* -> Invest in delivery reliability before any
   review-solicitation or support program; nothing else moves ratings as much.
2. **The Feb-Mar 2018 score crash was a carrier failure, not a company-wide
   one.** Transit +3.4 days concentrated in RJ (+20pp late) and coastal
   states; sellers flat at 3 days handling; promises tightened simultaneously.
   ~2,500 late orders, R$350k GMV, 54% 1-star. *(notebook 03)* -> Carrier SLA
   review, dynamic promise buffers, proactive delay comms, transit-time
   alerting (the incident was visible weeks early).
3. **Don't ship gate_40.** -0.82pp day-7 retention (p=0.002, powered,
   bootstrap-confirmed); guardrail agrees; SRM flag raised for the platform
   team. *(notebook 02)* -> Keep gate 30; test *earlier* placement next.
4. **This is an acquisition business pretending otherwise:** repeat rate 3.06%
   (correctly computed). -> Retention programs are premature; protect
   first-order experience (see #1) and measure repeat rate on
   `customer_unique_id` forever.
5. **Concentration is the merchandising roadmap:** 17/71 categories = 80% of
   revenue; SP = 38% of GMV; 90% single-item orders (but 3+-item baskets
   average R$302 vs R$130). -> Category quality efforts follow the Pareto list;
   cross-sell is a value lever, not a volume one.
6. **Freight is the margin story in specific categories:** electronics 29% of
   price, furniture ~25-26% - the same categories that review worst
   (office_furniture 3.49). -> Freight-heavy bulky categories need packaging/
   carrier negotiation before promotion.
7. **Report revenue from items grain (R$15.84M), cash from payments (R$16.01M),
   and never join-then-sum (R$16.57M is fiction).** *(RB-03)* -> The
   reconciliation query is now the team's onboarding exercise.
