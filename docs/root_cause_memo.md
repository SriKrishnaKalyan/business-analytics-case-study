# MEMO - Why review scores crashed in Feb-Mar 2018

**To:** CX Director (cc: COO, Logistics), **From:** Analytics
**Re:** Root cause of the Q1 review-score decline, one page

---

## The answer

**The score crash was caused by a carrier-side delivery failure concentrated on
routes into Rio de Janeiro and the coastal southeast, made worse by our own
delivery-promise algorithm tightening estimates at exactly the wrong moment.
Sellers and product quality played no role.** Scores fell from a 4.13 baseline
to ~3.85 for precisely the two months that late deliveries spiked (6.6% -> 16.0%
-> 21.4%), and recovered the moment deliveries did.

## The evidence (each point one query/chart away - `notebooks/03_root_cause.ipynb`)

1. **It's lateness, nothing else.** Late orders score 2.57 vs 4.29 on-time - a
   1.7-star penalty. Customers whose orders arrived on time during the crisis
   were exactly as happy as ever, which exonerates product, pricing and sellers
   in one stroke.
2. **The broken link is carrier transit.** Seller handling stayed flat at ~3
   days all period. Carrier transit blew out from ~9.5 to ~12.9 days.
3. **It's geographic.** Rio de Janeiro: 16% -> **36% late (+20pp)**; Espírito
   Santo, Bahia, Santa Catarina +15-19pp. São Paulo barely moved. (Timing and
   geography are consistent with the severe rains that hit the Rio coast in
   early 2018 - external context, not provable from our data.)
4. **We shot ourselves in the foot too.** In March the promise window
   *tightened* to 21.7 days (baseline ~23-24) while actual transit slowed  - 
   the estimate algorithm promised faster while carriers ran slower.
5. **Not a volume event.** Feb-Mar order volume was normal (unlike Black
   Friday, which caused the smaller Nov-2017 echo).

## The damage

**~2,500 late orders, ~R$350k of GMV affected, 54% of those customers left a
1-star review.** In a business where only ~3% of customers ever buy twice
(RB-09), a burned first-timer is likely gone for good - and public ratings
feed marketplace conversion.

## What we should do

1. **Hold the carrier accountable:** SLA review for the RJ/coastal corridor;
   qualify a secondary carrier for those routes before the next rainy season.
2. **Fix the promise algorithm:** buffers should *widen automatically* when
   observed transit degrades - it currently does the opposite.
3. **Warn customers proactively:** an expected delay communicated in advance
   does not review like an ambush; this directly attacks the 1.7-star gap.
4. **Watch the leading indicator:** carrier transit time was visibly degrading
   *weeks* before scores crashed. A weekly transit dashboard with an alert at
   +2 days over baseline turns the next incident into a non-event.

*Data: 96k delivered orders, 2017-2018. Analysis reproducible end-to-end from
the repo.*
