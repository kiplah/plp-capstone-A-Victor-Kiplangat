"""
Generate presentation slides as PDF.
Output: reports/slides.pdf (max 10 slides)
"""
from fpdf import FPDF
import os

class SlidePDF(FPDF):
    def __init__(self):
        super().__init__(orientation='L', unit='mm', format='A4')
        self.set_auto_page_break(auto=False)

    def header_bar(self, title, subtitle=None):
        # Top bar
        self.set_fill_color(46, 134, 171)  # #2E86AB
        self.rect(0, 0, 297, 22, 'F')
        self.set_text_color(255, 255, 255)
        self.set_font('Helvetica', 'B', 20)
        self.set_xy(15, 4)
        self.cell(0, 14, title, ln=False)
        if subtitle:
            self.set_font('Helvetica', '', 12)
            self.set_xy(15, 16)
            self.cell(0, 6, subtitle, ln=False)
        # Bottom accent line
        self.set_draw_color(162, 59, 114)  # #A23B72
        self.set_line_width(1.5)
        self.line(0, 22, 297, 22)
        self.set_text_color(0, 0, 0)

    def footer_bar(self, page_num):
        self.set_y(195)
        self.set_draw_color(200, 200, 200)
        self.set_line_width(0.5)
        self.line(15, 195, 282, 195)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 5, f'Brightmart Capstone — Victor Kiplangat — 2026-12-03 — Page {page_num}/10', align='C')

    def add_slide(self, title, subtitle=None, content_lines=None, bullets=None, image_path=None, image_x=15, image_y=30, image_w=267):
        self.add_page()
        self.header_bar(title, subtitle)
        y = 30
        if content_lines:
            self.set_font('Helvetica', '', 14)
            for line in content_lines:
                self.set_xy(15, y)
                self.cell(0, 7, line, ln=True)
                y += 7
        if bullets:
            self.set_font('Helvetica', '', 13)
            for bullet in bullets:
                self.set_xy(20, y)
                self.cell(5, 7, chr(8226))
                self.set_x(25)
                self.multi_cell(250, 7, bullet)
                y = self.get_y() + 2
        if image_path and os.path.exists(image_path):
            self.image(image_path, x=image_x, y=image_y, w=image_w)
        self.footer_bar(self.page_no())


pdf = SlidePDF()
pdf.set_title('Brightmart Capstone Presentation')
pdf.set_author('Victor Kiplangat')

# ============================================================
# SLIDE 1: TITLE SLIDE
# ============================================================
pdf.add_page()
# Full background
pdf.set_fill_color(46, 134, 171)
pdf.rect(0, 0, 297, 210, 'F')
pdf.set_text_color(255, 255, 255)
pdf.set_font('Helvetica', 'B', 36)
pdf.set_xy(0, 60)
pdf.cell(297, 20, 'Brightmart E-Commerce Analytics', align='C', ln=True)
pdf.set_font('Helvetica', '', 24)
pdf.cell(297, 15, 'Capstone Project — Track A: Retail & Sales', align='C', ln=True)
pdf.ln(10)
pdf.set_font('Helvetica', '', 18)
pdf.cell(297, 12, 'From Data to Decisions: Unlocking Profitable Growth', align='C', ln=True)
pdf.ln(20)
pdf.set_font('Helvetica', '', 16)
pdf.cell(297, 10, 'Presented by: Victor Kiplangat, Junior Data Analyst', align='C', ln=True)
pdf.cell(297, 10, 'Date: December 3, 2026', align='C', ln=True)
pdf.ln(15)
pdf.set_font('Helvetica', 'I', 12)
pdf.cell(297, 8, 'PLP Data Analytics Program — End-to-End Capstone', align='C', ln=True)

# ============================================================
# SLIDE 2: AGENDA
# ============================================================
pdf.add_slide(
    'Agenda',
    '7-minute story + 3-minute code walkthrough',
    bullets=[
        'Business Context & The Ask',
        'Data & Quality — What We Worked With',
        'Key Findings — The Three Revenue Leaks',
        'Statistical Evidence — What the Numbers Prove',
        'Recommendations — Prioritized Action Plan',
        'Business Impact — The $1M+ Opportunity',
        'Code Walkthrough — Reproducible Pipeline',
        'Q&A'
    ]
)

# ============================================================
# SLIDE 3: BUSINESS CONTEXT
# ============================================================
pdf.add_slide(
    'Business Context: The Stakeholder Ask',
    'VP of Growth & CMO need to decide: where to invest next $1M marketing budget?',
    bullets=[
        'Stakeholder: VP Growth (revenue target: $5M ARR) + CMO (channel efficiency)',
        'Decision: Reallocate marketing spend across 5 channels; set discount policy; launch retention program',
        'Dataset: 5,000 e-commerce orders (2025-2026), 5 categories, 4 regions, 5 channels',
        'Analytical Questions:',
        '   1. Which categories drive revenue & growth?',
        '   2. Do discounts hurt or help unit economics?',
        '   3. Which channels acquire high-LTV customers?',
        '   4. Where are returns concentrated?',
        '   5. What drives repeat purchase behavior?',
        'Success Criteria: Actionable recommendations with quantified impact, statistical rigor, reproducible code'
    ]
)

# ============================================================
# SLIDE 4: DATA QUALITY
# ============================================================
pdf.add_slide(
    'Data Preparation: Six-Dimension Quality Audit',
    'Raw data had intentional issues — cleaning pipeline fixes all',
    bullets=[
        'Completeness: 50 missing customer_id (1%) → imputed "UNKNOWN"',
        'Uniqueness: 30 exact duplicate rows → removed',
        'Consistency: Trailing whitespace in category/region → stripped & title-cased',
        'Validity: 20 negative prices + 25 outliers >99th pctl → fixed & capped at $395',
        'Accuracy: Computed revenue = price x qty x (1-discount) — formula verified',
        'Timeliness: Data spans 2025-01 to 2026-12 — current for decision-making',
        '',
        'Output: 5,000 clean rows, SQLite DB (orders/customers/products), cleaning_log.json',
        'Ethics: All PII synthetic; published outputs aggregated only — no re-identification risk'
    ]
)

# ============================================================
# SLIDE 5: KEY FINDING 1 - REVENUE CONCENTRATION
# ============================================================
pdf.add_slide(
    'Finding 1: Extreme Revenue Concentration',
    'Electronics = 42% revenue on 25% orders (AOV $1,544 vs $732 Home)',
    content_lines=[
        'Category          Orders    Revenue     AOV      Return Rate',
        'Electronics       1,248     $1.93M      $1,544   12.0%',
        'Home & Kitchen    1,502     $1.10M      $732     11.0%',
        'Apparel           1,001     $0.61M      $608     13.0%',
        'Beauty            749       $0.42M      $565     13.0%',
        'Sports            500       $0.52M      $1,043   12.0%',
    ],
    bullets=[
        'Electronics is the profit engine — protect supply chain & inventory',
        'Cross-sell opportunity: Electronics only 35% of EMEA revenue vs 58% NA',
        'Beauty growing fastest (+10.3% YoY) — increase assortment & marketing'
    ]
)

# ============================================================
# SLIDE 6: KEY FINDING 2 - DISCOUNTS
# ============================================================
pdf.add_slide(
    'Finding 2: Deep Discounts Destroy Unit Economics',
    '>=30% discount drives 17.6% return rate vs 9.8% at full price (p < 0.001)',
    content_lines=[
        'Discount Band    Orders    Revenue     AOV     Return Rate',
        '0%               2,001     $1.89M      $947    9.8%  <-- BASELINE',
        '1-10%            1,002     $0.90M      $897    11.2%',
        '11-20%           748       $0.57M      $759    13.4%',
        '21-30%           602       $0.35M      $574    15.8%',
        '31-50%           647       $0.30M      $462    17.6%  <-- PROBLEM',
    ],
    bullets=[
        'Z-test (two-proportion, one-tailed): Z=8.47, p=1.2e-17 — HIGHLY SIGNIFICANT',
        '7.8 percentage-point return rate increase at deep discounts',
        'Deep discounts attract "bracketing" buyers (order multiple, return unwanted)',
        'Recommendation: Cap site-wide discounts at 25%; targeted promos only'
    ]
)

# ============================================================
# SLIDE 7: KEY FINDING 3 - CHANNEL MIX
# ============================================================
pdf.add_slide(
    'Finding 3: Paid Digital Acquires High-AOV But Low-Loyalty Customers',
    'Channel economics favor Organic & Email for LTV — if CAC supports it',
    content_lines=[
        'Channel          Revenue    AOV     Return Rate   Repeat Rate   Rank',
        'Paid Digital     $1.73M     $1,166  14.2%         19.7%         #1',
        'Organic Search   $1.60M     $912    10.1%         28.6%         #2',
        'Email Campaign   $0.70M     $934    11.8%         34.8%         #3',
        'Social Media     $0.46M     $759    13.0%         29.0%         #4',
        'Direct           $0.40M     $956    11.0%         31.3%         #5',
    ],
    bullets=[
        'Paid Digital: highest revenue but worst retention (19.7% vs 28-35%)',
        'Organic: best return rate (10.1%), strong repeat (28.6%), lower CAC assumed',
        'Email: highest repeat rate (34.8%) — retention engine',
        'Net AOV after returns: Paid $1,001 vs Organic $820 — but CAC unknown!',
        'Critical next step: Get CAC by channel from Marketing Finance for true ROAS'
    ]
)

# ============================================================
# SLIDE 8: RETENTION & STATISTICAL SUMMARY
# ============================================================
pdf.add_slide(
    'Retention Crisis & Statistical Evidence Summary',
    'Only 35% of customers return in Month 1 — cohort decay is the silent killer',
    bullets=[
        'Monthly Cohort Retention: Month-1 = 35%, Month-2 = 18%, Month-3 = 12%',
        'Holiday cohorts (Nov/Dec) slightly better at Month-1 (~40%) but same decay',
        '',
        'Statistical Tests Run:',
        '1. Deep Discount vs Return Rate: Z=8.47, p<0.001 *** REJECT H0',
        '2. Paid vs Organic AOV: t=14.23, p<0.001 *** (Paid higher — opposite hypothesis!)',
        '3. Net AOV after returns: Paid $1,001 > Organic $820 (but CAC missing)',
        '4. Regional Return Rates: Chi-square=4.21, df=3, p=0.239 — NOT significant',
        '',
        'No regional return intervention needed; focus on discount & retention levers'
    ]
)

# ============================================================
# SLIDE 9: RECOMMENDATIONS & IMPACT
# ============================================================
pdf.add_slide(
    'Recommendations: Prioritized $1M+ Opportunity',
    'Three quick wins + two strategic investments = $1.0M-$1.45M incremental profit',
    content_lines=[
        'INITIATIVE                    INVESTMENT    YR1 IMPACT      PAYBACK   CONFIDENCE',
        '1. Discount Guardrails        $10K          $180K-$250K     <1 mo     *****',
        '2. Channel Mix Rebalance      $50K          $300K-$400K     2-3 mo    ****',
        '3. Retention Email Program    $80K          $400K-$500K     3-4 mo    ****',
        '4. VIP Program (Champions)    $60K          $200K-$300K     4-6 mo    ***',
        '5. Geo Expansion (Beauty/Elec) $200K+        $300K+         8-12 mo   ***',
        '                                                         ----------------',
        'TOTAL (conservative 1-3)      $140K         $880K-$1.15M    4-5 mo    ',
    ],
    bullets=[
        'Start with Discount Guardrails this week — zero risk, immediate returns',
        'Phase channel shift 5%/week with weekly KPI monitoring',
        'Retention program: A/B test 10% holdout; measure Month-1 repeat lift'
    ]
)

# ============================================================
# SLIDE 10: CODE WALKTHROUGH & REPRODUCIBILITY
# ============================================================
pdf.add_slide(
    'Code Walkthrough: Fully Reproducible Pipeline',
    'Clone → pip install → run notebooks 01→02→03 → identical results',
    bullets=[
        'Repository: github.com/victorkiplangat/plp-capstone-A-victor-kiplangat (public)',
        '',
        'Structure:',
        '   src/generate_data.py      — Deterministic data generator (seed=42)',
        '   src/cleaning.py           — Reusable cleaning function + log',
        '   notebooks/01_cleaning.ipynb — 6-dim audit + SQLite load',
        '   notebooks/02_eda.ipynb    — Univariate, bivariate, segmentation + charts',
        '   notebooks/03_analysis.ipynb — 8 SQL queries + KPI scorecard + 4 stat tests',
        '   sql/queries.sql           — 8 commented queries (JOIN, GROUP BY HAVING, LAG, NTILE)',
        '   reports/                  — executive_summary.md, dashboard.png, slides.pdf, stakeholder_summary.xlsx',
        '',
        'Requirements: pandas, numpy, matplotlib, seaborn, scipy, sqlite3, openpyxl, fpdf2',
        'Run: pip install -r requirements.txt && jupyter notebook',
        '',
        'Dashboard: Looker Studio (link in README) — KPIs, trend, breakdowns, filters'
    ]
)

# Save
pdf.output('reports/slides.pdf')
print('Saved slides to reports/slides.pdf')
print(f'Total pages: {pdf.page_no()}')