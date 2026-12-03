-- Brightmart Retail Analytics: SQL Queries for Capstone Analysis
-- Database: brightmart.db (orders, customers, products tables)
-- Author: Victor Kiplangat
-- Date: 2026-12-03
-- Each query addresses a specific analytical question from the project brief.

--------------------------------------------------------------------------------
-- QUERY 1: Category Performance — Revenue, AOV, Order Count, Return Rate
-- Purpose: Identify which product categories drive revenue and profitability.
-- Uses: GROUP BY with aggregation
--------------------------------------------------------------------------------
SELECT
    p.product_category,
    COUNT(o.order_id) AS order_count,
    SUM(o.line_revenue) AS total_revenue,
    AVG(o.line_revenue) AS avg_order_value,
    AVG(o.returned * 1.0) AS return_rate,
    SUM(o.line_revenue) * 1.0 / SUM(SUM(o.line_revenue)) OVER () AS revenue_share_pct
FROM orders o
JOIN products p ON o.product_id = p.product_id
GROUP BY p.product_category
ORDER BY total_revenue DESC;

--------------------------------------------------------------------------------
-- QUERY 2: Regional Performance with HAVING — Regions with >$200K Revenue
-- Purpose: Focus stakeholder attention on material regions.
-- Uses: GROUP BY with HAVING clause
--------------------------------------------------------------------------------
SELECT
    o.region,
    COUNT(o.order_id) AS order_count,
    SUM(o.line_revenue) AS total_revenue,
    AVG(o.line_revenue) AS avg_order_value,
    AVG(o.returned * 1.0) AS return_rate,
    COUNT(DISTINCT o.customer_id) AS unique_customers
FROM orders o
GROUP BY o.region
HAVING SUM(o.line_revenue) > 200000
ORDER BY total_revenue DESC;

--------------------------------------------------------------------------------
-- QUERY 3: Channel Profitability — Revenue, AOV, Return Rate, Repeat Rate
-- Purpose: Evaluate marketing channel unit economics for budget allocation.
-- Uses: JOIN (orders + customers), GROUP BY, window function for repeat rate
--------------------------------------------------------------------------------
WITH channel_base AS (
    SELECT
        o.acquisition_channel,
        COUNT(o.order_id) AS order_count,
        SUM(o.line_revenue) AS total_revenue,
        AVG(o.line_revenue) AS avg_order_value,
        AVG(o.returned * 1.0) AS return_rate,
        COUNT(DISTINCT o.customer_id) AS unique_customers
    FROM orders o
    GROUP BY o.acquisition_channel
),
customer_orders AS (
    SELECT
        o.acquisition_channel,
        o.customer_id,
        COUNT(o.order_id) AS cust_order_count
    FROM orders o
    GROUP BY o.acquisition_channel, o.customer_id
),
repeat_cust AS (
    SELECT
        acquisition_channel,
        COUNT(*) AS repeat_customers
    FROM customer_orders
    WHERE cust_order_count > 1
    GROUP BY acquisition_channel
)
SELECT
    cb.acquisition_channel,
    cb.order_count,
    cb.total_revenue,
    cb.avg_order_value,
    cb.return_rate,
    cb.unique_customers,
    COALESCE(rc.repeat_customers, 0) AS repeat_customers,
    COALESCE(rc.repeat_customers * 1.0 / cb.unique_customers, 0) AS repeat_customer_rate,
    -- Window function: revenue rank across channels
    RANK() OVER (ORDER BY cb.total_revenue DESC) AS revenue_rank
FROM channel_base cb
LEFT JOIN repeat_cust rc ON cb.acquisition_channel = rc.acquisition_channel
ORDER BY cb.total_revenue DESC;

--------------------------------------------------------------------------------
-- QUERY 4: Monthly Revenue Trend with Window Function — MoM Growth
-- Purpose: Track revenue trajectory and identify growth/decline months.
-- Uses: Window function (LAG) for month-over-month growth calculation
--------------------------------------------------------------------------------
WITH monthly_rev AS (
    SELECT
        strftime('%Y-%m', order_date) AS year_month,
        SUM(line_revenue) AS monthly_revenue,
        COUNT(order_id) AS monthly_orders,
        AVG(line_revenue) AS monthly_aov
    FROM orders
    GROUP BY strftime('%Y-%m', order_date)
)
SELECT
    year_month,
    monthly_revenue,
    monthly_orders,
    monthly_aov,
    -- Window function: previous month revenue
    LAG(monthly_revenue) OVER (ORDER BY year_month) AS prev_month_revenue,
    -- MoM growth %
    CASE
        WHEN LAG(monthly_revenue) OVER (ORDER BY year_month) IS NULL THEN NULL
        WHEN LAG(monthly_revenue) OVER (ORDER BY year_month) = 0 THEN NULL
        ELSE ROUND(
            (monthly_revenue - LAG(monthly_revenue) OVER (ORDER BY year_month))
            * 100.0 / LAG(monthly_revenue) OVER (ORDER BY year_month), 1
        )
    END AS mom_growth_pct
FROM monthly_rev
ORDER BY year_month;

--------------------------------------------------------------------------------
-- QUERY 5: Customer Lifetime Value (LTV) Estimation — Top 20% Customers
-- Purpose: Quantify Pareto concentration (80/20 rule) in customer base.
-- Uses: JOIN (orders + customers), GROUP BY, window function (NTILE for quintiles)
--------------------------------------------------------------------------------
WITH cust_ltv AS (
    SELECT
        c.customer_id,
        c.customer_name,
        c.customer_email,
        COUNT(o.order_id) AS total_orders,
        SUM(o.line_revenue) AS lifetime_revenue,
        AVG(o.line_revenue) AS avg_order_value,
        MIN(o.order_date) AS first_order_date,
        MAX(o.order_date) AS last_order_date,
        JULIANDAY(MAX(o.order_date)) - JULIANDAY(MIN(o.order_date)) AS customer_lifespan_days
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    WHERE c.customer_id != 'UNKNOWN'
    GROUP BY c.customer_id, c.customer_name, c.customer_email
),
cust_ranked AS (
    SELECT
        *,
        -- Window function: assign quintile by lifetime revenue
        NTILE(5) OVER (ORDER BY lifetime_revenue) AS revenue_quintile,
        -- Cumulative revenue share
        SUM(lifetime_revenue) OVER (ORDER BY lifetime_revenue DESC) * 1.0
            / SUM(lifetime_revenue) OVER () AS cum_revenue_share
    FROM cust_ltv
)
SELECT
    customer_id,
    customer_name,
    total_orders,
    lifetime_revenue,
    avg_order_value,
    customer_lifespan_days,
    revenue_quintile,
    ROUND(cum_revenue_share * 100, 1) AS cum_revenue_share_pct
FROM cust_ranked
WHERE revenue_quintile = 5  -- Top 20% by revenue
ORDER BY lifetime_revenue DESC
LIMIT 50;

--------------------------------------------------------------------------------
-- QUERY 6: Discount Impact Analysis — Revenue & Returns by Discount Band
-- Purpose: Test hypothesis that deep discounts hurt unit economics.
-- Uses: CASE expression for binning, GROUP BY, HAVING for material bands
--------------------------------------------------------------------------------
WITH discount_bands AS (
    SELECT
        o.*,
        CASE
            WHEN discount_pct = 0 THEN '0%'
            WHEN discount_pct <= 0.10 THEN '1-10%'
            WHEN discount_pct <= 0.20 THEN '11-20%'
            WHEN discount_pct <= 0.30 THEN '21-30%'
            ELSE '31-50%'
        END AS discount_band
    FROM orders o
)
SELECT
    discount_band,
    COUNT(order_id) AS order_count,
    SUM(line_revenue) AS total_revenue,
    AVG(line_revenue) AS avg_order_value,
    AVG(unit_price) AS avg_unit_price,
    AVG(quantity * 1.0) AS avg_quantity,
    AVG(returned * 1.0) AS return_rate,
    SUM(line_revenue) * 1.0 / SUM(SUM(line_revenue)) OVER () AS revenue_share_pct
FROM discount_bands
GROUP BY discount_band
HAVING COUNT(order_id) > 50  -- Only bands with meaningful volume
ORDER BY
    CASE discount_band
        WHEN '0%' THEN 1
        WHEN '1-10%' THEN 2
        WHEN '11-20%' THEN 3
        WHEN '21-30%' THEN 4
        WHEN '31-50%' THEN 5
    END;

--------------------------------------------------------------------------------
-- QUERY 7: Year-over-Year Growth by Category
-- Purpose: Identify growing/declining categories for strategic investment.
-- Uses: JOIN, GROUP BY, window function (LAG for YoY comparison)
--------------------------------------------------------------------------------
WITH yearly_cat AS (
    SELECT
        p.product_category,
        strftime('%Y', o.order_date) AS year,
        SUM(o.line_revenue) AS yearly_revenue,
        COUNT(o.order_id) AS yearly_orders
    FROM orders o
    JOIN products p ON o.product_id = p.product_id
    GROUP BY p.product_category, strftime('%Y', o.order_date)
)
SELECT
    product_category,
    year,
    yearly_revenue,
    yearly_orders,
    LAG(yearly_revenue) OVER (PARTITION BY product_category ORDER BY year) AS prev_year_revenue,
    CASE
        WHEN LAG(yearly_revenue) OVER (PARTITION BY product_category ORDER BY year) IS NULL THEN NULL
        WHEN LAG(yearly_revenue) OVER (PARTITION BY product_category ORDER BY year) = 0 THEN NULL
        ELSE ROUND(
            (yearly_revenue - LAG(yearly_revenue) OVER (PARTITION BY product_category ORDER BY year))
            * 100.0 / LAG(yearly_revenue) OVER (PARTITION BY product_category ORDER BY year), 1
        )
    END AS yoy_growth_pct
FROM yearly_cat
ORDER BY product_category, year;

--------------------------------------------------------------------------------
-- QUERY 8: Return Rate by Category × Region (Matrix)
-- Purpose: Operational insight — where are returns concentrated?
-- Uses: JOIN, GROUP BY with two dimensions
--------------------------------------------------------------------------------
SELECT
    p.product_category,
    o.region,
    COUNT(o.order_id) AS order_count,
    SUM(o.line_revenue) AS total_revenue,
    AVG(o.returned * 1.0) AS return_rate,
    SUM(CASE WHEN o.returned = 1 THEN o.line_revenue ELSE 0 END) AS returned_revenue
FROM orders o
JOIN products p ON o.product_id = p.product_id
GROUP BY p.product_category, o.region
ORDER BY p.product_category, return_rate DESC;

--------------------------------------------------------------------------------
-- END OF QUERIES
--------------------------------------------------------------------------------