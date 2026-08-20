# Business Analytics Case Study - Olist Marketplace

![CI](https://github.com/Sri0412/business-analytics-case-study/actions/workflows/ci.yml/badge.svg)

An end-to-end business-analytics case study on ~100K real orders from Olist, a
Brazilian e-commerce marketplace. I take the role of the newly-hired analyst
and produce the deliverables a working analyst actually ships: a SQL request
bank, a KPI framework with an executive dashboard, an A/B test readout, a
root-cause investigation with an executive memo, and an Excel what-if model.

> **The story in one line:** review scores crashed in Feb-Mar 2018, and the
> data shows exactly why: carrier transit failed on the Rio corridor while our
> own delivery promises tightened. Cost: ~2,500 late orders, R$350k of GMV,
> 54% of them 1-star reviews. In a separate engagement (a mobile-game studio's
> experiment - the marketplace data contains no A/B tests), the readout says
> don't ship the level-40 gate: it costs 0.82pp of day-7 retention (p=0.002).

This project is deliberately **analytics-only** - no ML, no APIs. The skills on
display are SQL fluency, metric judgment, experiment statistics, and
answer-first communication.

## Notes from building this

I come from an ML background, and this project was my deliberate deep-dive
into the analyst side of data work. The lesson that stuck hardest: join two
child tables before aggregating and revenue silently inflates by R$723k with
no error anywhere (query RB-03 demonstrates it on purpose) - grain discipline
turns out to matter more than any model. Experiment statistics were new
territory for me, and working through the A/B readout - why you check the
randomization before trusting a p-value - is still actively teaching me
things. This repo is as much my learning log as my portfolio piece.

## What's in here

| Deliverable | Where |
|-------------|-------|
| EDA of the 8-table relational model - grains, five data traps, and the anomaly that drives the investigation | [`notebooks/01_eda.ipynb`](notebooks/01_eda.ipynb) |
| **SQL request bank** - 13 stakeholder questions answered (CTEs, window functions, two deliberate trap demonstrations) | [`sql/`](sql/) + [`docs/request_bank.md`](docs/request_bank.md) |
| KPI framework (defined before charting) | [`docs/kpi_framework.md`](docs/kpi_framework.md) |
| **A/B test readout** - SRM audit, z-tests, bootstrap, power analysis, and a ship/no-ship memo. *Separate engagement on the Cookie Cats mobile-game experiment (90k players) - the marketplace data has no A/B tests to analyze* | [`notebooks/02_ab_test.ipynb`](notebooks/02_ab_test.ipynb) -> [`docs/ab_test_memo.md`](docs/ab_test_memo.md) |
| **Root-cause investigation** - the metric-drop autopsy, ending in a one-page executive memo | [`notebooks/03_root_cause.ipynb`](notebooks/03_root_cause.ipynb) -> [`docs/root_cause_memo.md`](docs/root_cause_memo.md) |
| Excel - formula-driven category margin model with a pivot summary | [`excel/category_model.xlsx`](excel/category_model.xlsx) |
| Power BI executive dashboard (3 pages) | [`dashboards/`](dashboards/) |

## Key findings

- **Late delivery is a 1.7-star event.** On-time orders average 4.29 stars,
  late ones 2.57, with 7x the one-star rate - the strongest single lever on
  customer sentiment.
- **The Feb-Mar 2018 score crash was a logistics incident, not a product
  problem.** Carrier transit time blew out from 9.5 to ~12.9 days, concentrated
  in Rio (+20 points of late rate) and the coastal southeast; seller handling
  stayed flat at 3 days throughout. The delivery-promise algorithm tightened
  estimates at the same time, compounding the damage.
- **Don't ship the level-40 gate.** The A/B test shows it costs 0.82pp of
  day-7 retention (p=0.002, adequately powered, bootstrap-confirmed) - and the
  experiment's own randomization failed a sample-ratio-mismatch check
  (p=0.009), which I flagged for an assignment-pipeline audit.
- **Two classic SQL traps, demonstrated on purpose:** join fan-out invents
  R$723k of revenue (RB-03), and using the wrong customer identifier makes the
  repeat-purchase rate exactly 0% (RB-09 - the real rate is 3.06%, which is
  its own strategic finding: this is an acquisition business, not a retention
  one).
- **Fix-first prioritization (not just "worst score"):** office_furniture has
  the lowest review score (3.49) but is low-volume; weighting score by revenue
  puts bed_bath_table first - the highest-revenue category (R$1.0M) carrying a
  below-average 3.90 score, i.e. a bad experience at scale.
- **Concentration everywhere:** São Paulo is 38% of GMV; 17 of 71 categories
  produce 80% of revenue; 90% of orders are single-item.

## Reproduce it

**Prerequisites:** Python 3.10+ and a running MySQL 8 server. If you don't
have MySQL installed, the quickest way is a Docker container:
`docker run -e MYSQL_ROOT_PASSWORD=yourpassword -p 3306:3306 -d mysql:8`
(otherwise, any local MySQL install works fine).

```bash
# 1. Install the Python dependencies
pip install -r requirements.txt

# 2. Create your local config: copy the template, then open .env in any
#    editor and set MYSQL_PASSWORD to your MySQL root password.
#    (.env is git-ignored - credentials never leave your machine.)
copy .env.example .env        # Windows      (macOS/Linux: cp .env.example .env)

# 3. Run the whole pipeline. The datasets download automatically via
#    kagglehub - no Kaggle account needed. This builds the MySQL warehouse,
#    enforces the data contracts, runs all 13 queries, and generates the
#    Excel model. Takes ~2-3 minutes.
python src/run_pipeline.py

# 4. Run the tests
pytest tests/ -q
```

Data: [Olist Brazilian E-Commerce](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
(CC BY-NC-SA 4.0) and the Cookie Cats A/B dataset. CI rebuilds the entire
pipeline against a MySQL service container on every push - the badge above is
the proof it reproduces on a clean machine.

## Stack

MySQL 8, Python (pandas, SciPy, statsmodels), Power BI, Excel, pytest +
GitHub Actions
