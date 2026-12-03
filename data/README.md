# Data Documentation

## Dataset: Brightmart E-Commerce Retail Transactions

**Source**: Synthetic dataset generated for this capstone project via `src/generate_data.py` (deterministic, seed=42).

**Date Accessed**: Generated on 2026-12-03 for the PLP Capstone Project.

**Licence**: CC0 1.0 Universal (Public Domain Dedication) — the generator script and its output are free to use, modify, and distribute.

**Grain**: Each row represents one line item in an e-commerce order. An order may span multiple rows if it contains multiple products (though in this dataset, each order_id appears once, representing a single-line order for simplicity).

**Size**: ~5,030 raw rows; ~5,000 clean rows after deduplication and cleaning.

## Files

| File | Description |
|------|-------------|
| `raw_retail_transactions.csv` | Raw output from `src/generate_data.py` (with intentional data quality issues) |
| `clean_retail_transactions.csv` | Cleaned output from `src/cleaning.py` |
| `cleaning_log.json` | Structured log of every cleaning step |
| `brightmart.db` | SQLite database created in Notebook 01 with `orders`, `customers`, and `products` tables |

## Field Dictionary (Clean Data)

| Field | Type | Description |
|-------|------|-------------|
| `order_id` | string | Unique order identifier (e.g., `ORD-10042`) |
| `customer_id` | string | Customer identifier (e.g., `CUST-1245`); `UNKNOWN` if missing |
| `customer_name` | string | Synthetic customer name |
| `customer_email` | string | Synthetic customer email |
| `order_date` | datetime | Order timestamp (UTC) |
| `product_category` | string | One of: Electronics, Home & Kitchen, Apparel, Beauty, Sports |
| `unit_price` | float | Price per unit (cleaned: non-negative, outliers capped at 99th pctl) |
| `quantity` | int | Number of units ordered |
| `discount_pct` | float | Discount as proportion (0.00–0.50) |
| `region` | string | Geographic region: North America, EMEA, APAC, Latin America |
| `acquisition_channel` | string | Marketing channel: Organic Search, Paid Digital, Email Campaign, Social Media, Direct |
| `returned` | int | 1 if order was returned, 0 otherwise |
| `line_revenue` | float | Derived: `unit_price * quantity * (1 - discount_pct)` |
| `order_year` / `order_month` / `order_quarter` / `order_dayofweek` | int | Derived date parts |

## How to Regenerate

```bash
python src/generate_data.py   # creates data/raw_retail_transactions.csv
python src/cleaning.py        # creates data/clean_retail_transactions.csv + cleaning_log.json
```

Both scripts use fixed seeds for full reproducibility.

---

## Ethics and Privacy Statement

### Personal / Sensitive Fields in Raw Data
| Field | Sensitivity | Reason |
|-------|-------------|--------|
| `customer_id` | Pseudonymous identifier | Could link to real customer if combined with external data |
| `customer_name` | Direct identifier | Full name — directly identifies a person |
| `customer_email` | Direct identifier | Email address — directly identifies a person |

### Actions Taken
1. **Pseudonymisation**: The generator creates *synthetic* names and emails (`Customer_1234`, `user_1234@example.com`) — no real personal data exists in the dataset.
2. **No linkage**: `customer_id` is a synthetic key with no external mapping.
3. **Published outputs** (dashboards, reports, Excel summary) contain only aggregated metrics (revenue by category, region, channel; return rates; KPIs). No row-level data with `customer_id`, `customer_name`, or `customer_email` is exported.
4. **SQLite database** in the repo includes a `customers` table for referential integrity, but it contains only the synthetic identifiers and no external PII.

### Conclusion
Because all identifiers are fully synthetic and no real personal data was ever collected or processed, the published outputs cannot identify any real individual. The dataset poses **no privacy risk** under GDPR, CCPA, or similar frameworks.