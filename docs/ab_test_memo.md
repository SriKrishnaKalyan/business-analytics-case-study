# MEMO - Gate-placement experiment: recommendation

**To:** Growth team, **From:** Analytics, **Re:** gate_30 -> gate_40 A/B test
**Decision requested:** ship or hold the level-40 gate

---

## Recommendation: DO NOT ship gate_40. Keep the gate at level 30.

Moving the gate from level 30 to level 40 **reduced day-7 retention by 0.82
percentage points** (19.02% -> 18.20%) - a ~4.5% relative decline in our primary
metric. The result is statistically solid (p = 0.002; 95% CI +0.31 to +1.33pp
in favor of gate_30; bootstrap confirms in 99.9% of resamples) and the
experiment had adequate power to detect it (minimum detectable effect 0.72pp).
The day-1 guardrail points the same direction (+0.59pp for gate_30, p = 0.07).

## Why this matters in money terms
Day-7 retention is our best leading indicator of long-term play and
monetization. At current install volumes, a 4.5% relative drop in week-one
retainers compounds into a materially smaller paying base. There is no
compensating win anywhere in the measured metrics.

## The likely mechanism (why "less friction" lost)
The early gate appears to work *with* player psychology, not against it: a
forced pause at level 30 creates a natural session break and an
anticipation effect. Pushing friction later lets early bingeing burn interest
before a habit forms. Recommendation for design: treat gate placement as a
retention lever, not merely a monetization one.

## One flag for the platform team 
The randomization check failed: the achieved split (44,700 vs 45,489) is
statistically unlikely under 50/50 assignment (SRM p = 0.009). Our
recommendation is robust to this - we are keeping the status quo - but
**assignment logs should be audited before the next experiment**, where an
undetected imbalance could flip a launch decision.

## What I'd do next
1. Audit the assignment pipeline (the SRM flag).
2. If design wants to revisit gate placement, test *earlier* (e.g., level 20)
   rather than later - the evidence direction suggests earlier friction helps.
3. Add a monetization metric (day-14 conversion) as a co-primary next time.

*Analysis: `notebooks/02_ab_test.ipynb` (SRM check, z-tests, bootstrap, power
analysis). Data: 90,189 new players, randomized.*
