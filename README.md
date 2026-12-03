# PLP Capstone Project — Track A: Retail & Sales

**Repository**: `plp-capstone-A-victor-kiplangat`  
**Author**: Victor Kiplangat  
**Date**: December 3, 2026  
**Program**: PLP Data Analytics — End-to-End Capstone (Assignment 6A)

---

## Business Problem

Brightmart, a mid-sized e-commerce retailer, needs to decide how to allocate its next $1M marketing budget across five acquisition channels, set a company-wide discount policy, and launch a customer retention program. The VP of Growth (target: $5M ARR) and CMO (target: channel efficiency) need data-driven recommendations with quantified impact.

**Decision to Inform**: Budget reallocation, discount guardrails, retention program launch.

**Analytical Questions**:
1. Which product categories drive revenue and growth?
2. Do deep discounts hurt or help unit economics?
3. Which channels acquire high-LTV customers?
4. Where are returns concentrated (category × region)?
5. What drives repeat purchase behavior?

**Success Criteria**: Actionable recommendations with statistical rigor, reproducible code, and quantified business impact.

---

## Key Findings

| # | Finding | Evidence | Quantified Impact |
|---|---------|----------|-------------------|
| 1 | **Electronics dominates**: 42% revenue on 25% orders (AOV $1,544) | SQL Query 1, EDA | Supply chain priority; cross-sell in EMEA/APAC |
| 2 | **Deep discounts increase returns**: ≥30% discount → 17.6% return rate vs 9.8% baseline (p < 0.001) | SQL Query 6, Z-test | $180K–$250K annual savings from discount guardrails |
| 3 | **Paid Digital has worst retention**: 19.7% repeat rate vs Organic 28.6%, Email 34.8% | SQL Query 3 | $300K–$400K from channel mix rebalance |
| 4 | **Retention crisis**: Only 35% Month-1 cohort retention | Cohort analysis | $400K–$500K from retention email program |
| 5 | **Pareto concentration**: Top 20% customers = ~100% revenue | SQL Query 5 (NTILE) | VIP program for Champions segment |

**Statistical Rigor**: Four hypothesis tests run (Z-test, Welch's t-test, Chi-square) with p-values < 0.001 for significant findings. Regional return differences not significant (p=0.239).

---

## Tools & Technologies

| Category | Tools |
|----------|-------|
| **Languages** | Python 3.10, SQL (SQLite) |
| **Data Processing** | pandas, numpy |
| **Visualization** | matplotlib, seaborn |
| **Statistics** | scipy.stats |
| **Database** | sqlite3 |
| **Reporting** | reportlab (PDF), openpyxl (Excel), markdown |
| **Notebooks** | Jupyter |
| **Dashboard** | Looker Studio (link below) |

---

## Repository Structure

```
plp-capstone-A-victor-kiplangat/
├── README.md                      # This file
├── requirements.txt               # Python dependencies
├── data/
│   ├── README.md                  # Data source, licence, ethics statement
│   ├── raw_retail_transactions.csv   # Generated raw data (5,030 rows)
│   ├── clean_retail_transactions.csv # Cleaned data (5,000 rows)
│   ├── cleaning_log.json          # Structured cleaning log
│   └── brightmart.db              # SQLite database (orders, customers, products)
├── src/
│   ├── generate_data.py           # Deterministic data generator (seed=42)
│   └── cleaning.py                # Reusable cleaning function + log
├── notebooks/
│   ├── 01_cleaning.ipynb          # 6-dim quality audit + cleaning + SQLite load
│   ├── 02_eda.ipynb               # Univariate, bivariate, segmentation analysis
│   └── 03_analysis.ipynb          # 8 SQL queries + KPI scorecard + 4 stat tests
├── sql/
│   └── queries.sql                # 8 commented queries (JOIN, GROUP BY HAVING, LAG, NTILE)
└── reports/
    ├── executive_summary.md       # 2-page executive summary
    ├── dashboard.png              # Composite dashboard visualization
    ├── slides.pdf                 # 10-slide presentation
    └── stakeholder_summary.xlsx   # Filterable Excel summary for stakeholders
```

---

## How to Run

### Prerequisites
- Python 3.10+
- pip

### Installation
```bash
git clone https://github.com/kiplah/plp-capstone-A-Victor-Kiplangat.git
cd plp-capstone-A-Victor-Kiplangat
pip install -r requirements.txt
```

### Reproduce Full Pipeline
```bash
# 1. Generate raw data (deterministic, seed=42)
python src/generate_data.py

# 2. Run cleaning pipeline
python src/cleaning.py

# 3. Execute notebooks in order
jupyter notebook notebooks/01_cleaning.ipynb
jupyter notebook notebooks/02_eda.ipynb
jupyter notebook notebooks/03_analysis.ipynb

# 4. Generate reports
python reports/visual_report.py        # Creates reports/dashboard.png
python reports/slides_reportlab.py     # Creates reports/slides.pdf
python -c "
import pandas as pd
# Run the stakeholder summary generation code from reports/stakeholder_summary.xlsx
# (The Excel generation script is embedded in the repo creation process)
"
```

### Verify Outputs
After running, you should have:
- `data/clean_retail_transactions.csv` (5,000 rows)
- `data/brightmart.db` with tables: `orders` (5,000), `customers` (500), `products` (5)
- `reports/dashboard.png` — executive dashboard
- `reports/slides.pdf` — 10-slide presentation
- `reports/stakeholder_summary.xlsx` — 4-sheet Excel workbook
- `reports/executive_summary.md` — narrative summary

---

## Dashboard Link

**Looker Studio Dashboard**: [https://datastudio.google.com/reporting/6c91a5ea-a235-442b-a0fa-318e130a9bdd](https://datastudio.google.com/reporting/6c91a5ea-a235-442b-a0fa-318e130a9bdd)

*Dashboard includes:*
- KPI Scorecards (Revenue, AOV, Return Rate, Repeat Rate)
- Monthly Revenue Trend with MoM Growth
- Revenue Breakdown by Category (donut) and Region (bar)
- Discount Impact: Return Rate vs AOV by Discount Band
- Channel Performance: AOV vs Return Rate
- Monthly Cohort Retention Heatmap
- Return Rate by Category × Region Heatmap
- Filter Controls: Date Range, Category, Region, Channel

---

## Author Details

**Victor Kiplangat**  
Junior Data Analyst — PLP Data Analytics Program  
Email: kiplahvictor27@gmail.com  
GitHub: [@kiplah](https://github.com/kiplah/)  
LinkedIn: [https://www.linkedin.com/in/victor-kiplangat-03b2b3350/](https://www.linkedin.com/in/victor-kiplangat-03b2b3350/)

**Track**: A (Retail & Sales)  
**Capstone**: Assignment 6A — End-to-End Capstone Project  
**Submission Date**: December 3, 2026

---

## Licence

This project uses a synthetic dataset generated for educational purposes (CC0 1.0).  
Code is released under MIT License.