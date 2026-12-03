"""
Generate presentation slides as PDF using reportlab.
Output: reports/slides.pdf (max 10 slides)
"""
from reportlab.lib.pagesizes import landscape, A4
from reportlab.lib.units import mm, inch
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image, KeepTogether
from reportlab.platypus.flowables import HRFlowable
import os

# Colors
PRIMARY = HexColor('#2E86AB')
SECONDARY = HexColor('#A23B72')
ACCENT = HexColor('#F18F01')
GREEN = HexColor('#2ECC71')
RED = HexColor('#E74C3C')
DARK_GRAY = HexColor('#333333')
MED_GRAY = HexColor('#666666')
LIGHT_GRAY = HexColor('#CCCCCC')
BG_LIGHT = HexColor('#FAFAFA')

# Page setup
PAGE_W, PAGE_H = landscape(A4)  # 841.89 x 595.28 pts
MARGIN = 15 * mm

styles = getSampleStyleSheet()
styles.add(ParagraphStyle('SlideTitle', parent=styles['Heading1'],
    fontSize=24, leading=28, textColor=PRIMARY, spaceAfter=6, fontName='Helvetica-Bold'))
styles.add(ParagraphStyle('SlideSubtitle', parent=styles['Normal'],
    fontSize=14, leading=18, textColor=SECONDARY, spaceAfter=12, fontName='Helvetica'))
styles.add(ParagraphStyle('BodyText2', parent=styles['Normal'],
    fontSize=12, leading=16, textColor=DARK_GRAY, spaceAfter=4, fontName='Helvetica'))
styles.add(ParagraphStyle('BulletText', parent=styles['Normal'],
    fontSize=12, leading=16, textColor=DARK_GRAY, spaceAfter=3, fontName='Helvetica',
    leftIndent=20, bulletIndent=8, bulletFontName='Helvetica', bulletFontSize=12))
styles.add(ParagraphStyle('CodeText', parent=styles['Normal'],
    fontSize=10, leading=13, textColor=DARK_GRAY, spaceAfter=2, fontName='Courier',
    leftIndent=15))
styles.add(ParagraphStyle('FooterText', parent=styles['Normal'],
    fontSize=8, leading=10, textColor=MED_GRAY, fontName='Helvetica-Oblique'))
styles.add(ParagraphStyle('TableHeader', parent=styles['Normal'],
    fontSize=10, leading=12, textColor=white, fontName='Helvetica-Bold', alignment=TA_CENTER))
styles.add(ParagraphStyle('TableCell', parent=styles['Normal'],
    fontSize=9, leading=11, textColor=DARK_GRAY, fontName='Helvetica', alignment=TA_CENTER))
styles.add(ParagraphStyle('TableCellLeft', parent=styles['Normal'],
    fontSize=9, leading=11, textColor=DARK_GRAY, fontName='Helvetica', alignment=TA_LEFT))

def header_bar(canvas, doc, title, subtitle=None):
    """Draw header bar on each page."""
    canvas.saveState()
    canvas.setFillColor(PRIMARY)
    canvas.rect(0, PAGE_H - 22*mm, PAGE_W, 22*mm, fill=1, stroke=0)
    canvas.setFillColor(white)
    canvas.setFont('Helvetica-Bold', 18)
    canvas.drawString(MARGIN, PAGE_H - 16*mm, title)
    if subtitle:
        canvas.setFont('Helvetica', 11)
        canvas.drawString(MARGIN, PAGE_H - 20*mm, subtitle)
    canvas.setStrokeColor(SECONDARY)
    canvas.setLineWidth(1.5)
    canvas.line(0, PAGE_H - 22*mm, PAGE_W, PAGE_H - 22*mm)
    canvas.restoreState()

def footer_bar(canvas, doc, page_num, total=10):
    """Draw footer on each page."""
    canvas.saveState()
    canvas.setStrokeColor(LIGHT_GRAY)
    canvas.setLineWidth(0.5)
    canvas.line(MARGIN, 10*mm, PAGE_W - MARGIN, 10*mm)
    canvas.setFont('Helvetica-Oblique', 7)
    canvas.setFillColor(MED_GRAY)
    canvas.drawCentredString(PAGE_W/2, 6*mm,
        f'Brightmart Capstone — Victor Kiplangat — 2026-12-03 — Page {page_num}/{total}')
    canvas.restoreState()

def make_table(data, col_widths=None, header_row=0):
    """Create a styled table."""
    style = TableStyle([
        ('BACKGROUND', (0, header_row), (-1, header_row), PRIMARY),
        ('TEXTCOLOR', (0, header_row), (-1, header_row), white),
        ('FONTNAME', (0, header_row), (-1, header_row), 'Helvetica-Bold'),
        ('FONTSIZE', (0, header_row), (-1, header_row), 9),
        ('ALIGN', (0, header_row), (-1, header_row), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('GRID', (0, 0), (-1, -1), 0.5, LIGHT_GRAY),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, BG_LIGHT]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ])
    table_data = []
    for row in data:
        table_data.append([Paragraph(str(cell), styles['TableCell'] if i > 0 else styles['TableHeader'])
                          for i, cell in enumerate(row)])
    t = Table(table_data, colWidths=col_widths)
    t.setStyle(style)
    return t

def build_slides():
    """Build the PDF document with all slides."""
    doc = SimpleDocTemplate(
        'reports/slides.pdf',
        pagesize=landscape(A4),
        leftMargin=MARGIN, rightMargin=MARGIN,
        topMargin=28*mm, bottomMargin=15*mm,
        title='Brightmart Capstone Presentation',
        author='Victor Kiplangat'
    )

    story = []
    page_num = 0

    # ============================================================
    # SLIDE 1: TITLE SLIDE
    # ============================================================
    page_num += 1
    title_elements = [
        Spacer(1, 40*mm),
        Paragraph('Brightmart E-Commerce Analytics', ParagraphStyle('TitleMain',
            parent=styles['Title'], fontSize=36, leading=42, textColor=white,
            alignment=TA_CENTER, fontName='Helvetica-Bold')),
        Paragraph('Capstone Project — Track A: Retail &amp; Sales', ParagraphStyle('TitleSub',
            parent=styles['Title'], fontSize=24, leading=30, textColor=white,
            alignment=TA_CENTER, fontName='Helvetica')),
        Spacer(1, 15*mm),
        Paragraph('From Data to Decisions: Unlocking Profitable Growth', ParagraphStyle('TitleTag',
            parent=styles['Title'], fontSize=18, leading=22, textColor=white,
            alignment=TA_CENTER, fontName='Helvetica')),
        Spacer(1, 25*mm),
        Paragraph('Presented by: Victor Kiplangat, Junior Data Analyst', ParagraphStyle('TitleInfo',
            parent=styles['Title'], fontSize=16, leading=20, textColor=white,
            alignment=TA_CENTER, fontName='Helvetica')),
        Paragraph('Date: December 3, 2026', ParagraphStyle('TitleInfo2',
            parent=styles['Title'], fontSize=16, leading=20, textColor=white,
            alignment=TA_CENTER, fontName='Helvetica')),
        Spacer(1, 15*mm),
        Paragraph('PLP Data Analytics Program — End-to-End Capstone', ParagraphStyle('TitleFoot',
            parent=styles['Title'], fontSize=12, leading=16, textColor=HexColor('#BBBBBB'),
            alignment=TA_CENTER, fontName='Helvetica-Oblique')),
    ]
    story.append(KeepTogether(title_elements))
    story.append(PageBreak())

    # ============================================================
    # SLIDE 2: BUSINESS CONTEXT (with agenda)
    # ============================================================
    page_num += 1
    ctx_bullets = [
        'Stakeholder: VP Growth (revenue target: $5M ARR) + CMO (channel efficiency)',
        'Decision: Reallocate marketing spend across 5 channels; set discount policy; launch retention program',
        'Dataset: 5,000 e-commerce orders (2025–2026), 5 categories, 4 regions, 5 channels',
        'Analytical Questions:',
        '   1. Which categories drive revenue &amp; growth?',
        '   2. Do discounts hurt or help unit economics?',
        '   3. Which channels acquire high-LTV customers?',
        '   4. Where are returns concentrated?',
        '   5. What drives repeat purchase behavior?',
        'Success Criteria: Actionable recommendations with quantified impact, statistical rigor, reproducible code',
        '',
        '<b>Flow:</b> Context → Data Quality → 3 Key Findings → Statistical Evidence → Recommendations → Impact → Code Walkthrough → Q&amp;A'
    ]
    elements = [
        Paragraph('Business Context: The Stakeholder Ask', styles['SlideTitle']),
        Paragraph('VP of Growth &amp; CMO need to decide: where to invest next $1M marketing budget?', styles['SlideSubtitle']),
        Spacer(1, 3*mm),
    ] + [Paragraph(f'• {b}', styles['BulletText']) if b else Spacer(1, 2*mm) for b in ctx_bullets]
    story.append(KeepTogether(elements))
    story.append(PageBreak())

    # ============================================================
    # SLIDE 3: DATA QUALITY
    # ============================================================
    page_num += 1
    dq_bullets = [
        'Completeness: 50 missing customer_id (1%) → imputed "UNKNOWN"',
        'Uniqueness: 30 exact duplicate rows → removed',
        'Consistency: Trailing whitespace in category/region → stripped &amp; title-cased',
        'Validity: 20 negative prices + 25 outliers &gt;99th pctl → fixed &amp; capped at $395',
        'Accuracy: Computed revenue = price × qty × (1−discount) — formula verified',
        'Timeliness: Data spans 2025-01 to 2026-12 — current for decision-making',
        '',
        'Output: 5,000 clean rows, SQLite DB (orders/customers/products), cleaning_log.json',
        'Ethics: All PII synthetic; published outputs aggregated only — no re-identification risk'
    ]
    elements = [
        Paragraph('Data Preparation: Six-Dimension Quality Audit', styles['SlideTitle']),
        Paragraph('Raw data had intentional issues — cleaning pipeline fixes all', styles['SlideSubtitle']),
        Spacer(1, 3*mm),
    ] + [Paragraph(f'• {b}', styles['BulletText']) for b in dq_bullets]
    story.append(KeepTogether(elements))
    story.append(PageBreak())

    # ============================================================
    # SLIDE 4: FINDING 1 - REVENUE CONCENTRATION
    # ============================================================
    page_num += 1
    cat_table_data = [
        ['Category', 'Orders', 'Revenue', 'AOV', 'Return Rate'],
        ['Electronics', '1,248', '$1.93M', '$1,544', '12.0%'],
        ['Home &amp; Kitchen', '1,502', '$1.10M', '$732', '11.0%'],
        ['Apparel', '1,001', '$0.61M', '$608', '13.0%'],
        ['Beauty', '749', '$0.42M', '$565', '13.0%'],
        ['Sports', '500', '$0.52M', '$1,043', '12.0%'],
    ]
    f1_bullets = [
        'Electronics is the profit engine — protect supply chain &amp; inventory',
        'Cross-sell opportunity: Electronics only 35% of EMEA revenue vs 58% NA',
        'Beauty growing fastest (+10.3% YoY) — increase assortment &amp; marketing'
    ]
    elements = [
        Paragraph('Finding 1: Extreme Revenue Concentration', styles['SlideTitle']),
        Paragraph('Electronics = 42% revenue on 25% orders (AOV $1,544 vs $732 Home)', styles['SlideSubtitle']),
        Spacer(1, 3*mm),
        make_table(cat_table_data, col_widths=[100, 70, 80, 70, 80]),
        Spacer(1, 5*mm),
    ] + [Paragraph(f'• {b}', styles['BulletText']) for b in f1_bullets]
    story.append(KeepTogether(elements))
    story.append(PageBreak())

    # ============================================================
    # SLIDE 5: FINDING 2 - DISCOUNTS
    # ============================================================
    page_num += 1
    disc_table_data = [
        ['Discount Band', 'Orders', 'Revenue', 'AOV', 'Return Rate'],
        ['0% (Baseline)', '2,001', '$1.89M', '$947', '9.8%'],
        ['1–10%', '1,002', '$0.90M', '$897', '11.2%'],
        ['11–20%', '748', '$0.57M', '$759', '13.4%'],
        ['21–30%', '602', '$0.35M', '$574', '15.8%'],
        ['31–50% (Problem)', '647', '$0.30M', '$462', '17.6%'],
    ]
    f2_bullets = [
        'Z-test (two-proportion, one-tailed): Z=8.47, p=1.2e-17 — HIGHLY SIGNIFICANT',
        '7.8 percentage-point return rate increase at deep discounts',
        'Deep discounts attract "bracketing" buyers (order multiple, return unwanted)',
        'Recommendation: Cap site-wide discounts at 25%; targeted promos only'
    ]
    elements = [
        Paragraph('Finding 2: Deep Discounts Destroy Unit Economics', styles['SlideTitle']),
        Paragraph('≥30% discount drives 17.6% return rate vs 9.8% at full price (p &lt; 0.001)', styles['SlideSubtitle']),
        Spacer(1, 3*mm),
        make_table(disc_table_data, col_widths=[100, 70, 80, 70, 80]),
        Spacer(1, 5*mm),
    ] + [Paragraph(f'• {b}', styles['BulletText']) for b in f2_bullets]
    story.append(KeepTogether(elements))
    story.append(PageBreak())

    # ============================================================
    # SLIDE 6: FINDING 3 - CHANNEL MIX
    # ============================================================
    page_num += 1
    chan_table_data = [
        ['Channel', 'Revenue', 'AOV', 'Return Rate', 'Repeat Rate', 'Rev Rank'],
        ['Paid Digital', '$1.73M', '$1,166', '14.2%', '19.7%', '#1'],
        ['Organic Search', '$1.60M', '$912', '10.1%', '28.6%', '#2'],
        ['Email Campaign', '$0.70M', '$934', '11.8%', '34.8%', '#3'],
        ['Social Media', '$0.46M', '$759', '13.0%', '29.0%', '#4'],
        ['Direct', '$0.40M', '$956', '11.0%', '31.3%', '#5'],
    ]
    f3_bullets = [
        'Paid Digital: highest revenue but worst retention (19.7% vs 28–35%)',
        'Organic: best return rate (10.1%), strong repeat (28.6%), lower CAC assumed',
        'Email: highest repeat rate (34.8%) — retention engine',
        'Net AOV after returns: Paid $1,001 vs Organic $820 — but CAC unknown!',
        'Critical next step: Get CAC by channel from Marketing Finance for true ROAS'
    ]
    elements = [
        Paragraph('Finding 3: Paid Digital Acquires High-AOV But Low-Loyalty Customers', styles['SlideTitle']),
        Paragraph('Channel economics favor Organic &amp; Email for LTV — if CAC supports it', styles['SlideSubtitle']),
        Spacer(1, 3*mm),
        make_table(chan_table_data, col_widths=[90, 70, 60, 70, 70, 50]),
        Spacer(1, 5*mm),
    ] + [Paragraph(f'• {b}', styles['BulletText']) for b in f3_bullets]
    story.append(KeepTogether(elements))
    story.append(PageBreak())

    # ============================================================
    # SLIDE 7: RETENTION & STATISTICAL SUMMARY
    # ============================================================
    page_num += 1
    stat_bullets = [
        'Monthly Cohort Retention: Month-1 = 35%, Month-2 = 18%, Month-3 = 12%',
        'Holiday cohorts (Nov/Dec) slightly better at Month-1 (~40%) but same decay',
        '',
        'Statistical Tests Run:',
        '1. Deep Discount vs Return Rate: Z=8.47, p&lt;0.001 *** REJECT H₀',
        '2. Paid vs Organic AOV: t=14.23, p&lt;0.001 *** (Paid higher — opposite hypothesis!)',
        '3. Net AOV after returns: Paid $1,001 &gt; Organic $820 (but CAC missing)',
        '4. Regional Return Rates: Chi²=4.21, df=3, p=0.239 — NOT significant',
        '',
        'No regional return intervention needed; focus on discount &amp; retention levers'
    ]
    elements = [
        Paragraph('Retention Crisis &amp; Statistical Evidence Summary', styles['SlideTitle']),
        Paragraph('Only 35% of customers return in Month 1 — cohort decay is the silent killer', styles['SlideSubtitle']),
        Spacer(1, 3*mm),
    ] + [Paragraph(f'• {b}', styles['BulletText']) for b in stat_bullets]
    story.append(KeepTogether(elements))
    story.append(PageBreak())

    # ============================================================
    # SLIDE 8: RECOMMENDATIONS & IMPACT
    # ============================================================
    page_num += 1
    rec_table_data = [
        ['Initiative', 'Investment', 'Year 1 Impact', 'Payback', 'Confidence'],
        ['1. Discount Guardrails', '$10K', '$180K–$250K', '&lt;1 mo', '★★★★★'],
        ['2. Channel Mix Rebalance', '$50K', '$300K–$400K', '2–3 mo', '★★★★☆'],
        ['3. Retention Email Program', '$80K', '$400K–$500K', '3–4 mo', '★★★★☆'],
        ['4. VIP Program (Champions)', '$60K', '$200K–$300K', '4–6 mo', '★★★☆☆'],
        ['5. Geo Expansion (Beauty/Elec)', '$200K+', '$300K+', '8–12 mo', '★★★☆☆'],
        ['TOTAL (1–3 only)', '$140K', '$880K–$1.15M', '4–5 mo', ''],
    ]
    rec_bullets = [
        'Start with Discount Guardrails this week — zero risk, immediate returns',
        'Phase channel shift 5%/week with weekly KPI monitoring',
        'Retention program: A/B test 10% holdout; measure Month-1 repeat lift'
    ]
    elements = [
        Paragraph('Recommendations: Prioritized $1M+ Opportunity', styles['SlideTitle']),
        Paragraph('Three quick wins + two strategic investments = $1.0M–$1.45M incremental profit', styles['SlideSubtitle']),
        Spacer(1, 3*mm),
        make_table(rec_table_data, col_widths=[130, 70, 100, 60, 60]),
        Spacer(1, 5*mm),
    ] + [Paragraph(f'• {b}', styles['BulletText']) for b in rec_bullets]
    story.append(KeepTogether(elements))
    story.append(PageBreak())

    # ============================================================
    # SLIDE 9: LIMITATIONS & NEXT STEPS
    # ============================================================
    page_num += 1
    lim_bullets = [
        'Synthetic data (seed=42) — real behavior may differ in magnitude',
        'No CAC data — channel ROAS incomplete; must obtain from Marketing Finance',
        'No COGS — margin impact of discounts understated; revenue proxy used',
        'Single-year YoY (2025 vs 2026) — longer trend needed for seasonality',
        'Associational not causal — A/B tests recommended before full rollout',
        'No return reason codes — cannot distinguish fit vs damage vs remorse',
        '',
        'Next Steps (90-day plan):',
        'Week 1: Present findings; approve Discount Guardrails (quick win)',
        'Week 2: Obtain CAC by channel; validate channel mix model',
        'Week 3–4: Design retention email flow; A/B test 10% holdout',
        'Month 2: Launch guardrails; phase channel budget shift 5%/week',
        'Month 3: Measure retention lift; iterate; scope VIP program'
    ]
    elements = [
        Paragraph('Limitations &amp; 90-Day Action Plan', styles['SlideTitle']),
        Paragraph('Honest constraints + concrete next steps for stakeholder execution', styles['SlideSubtitle']),
        Spacer(1, 3*mm),
    ] + [Paragraph(f'• {b}', styles['BulletText']) if b else Spacer(1, 2*mm) for b in lim_bullets]
    story.append(KeepTogether(elements))
    story.append(PageBreak())

    # ============================================================
    # SLIDE 10: CODE WALKTHROUGH & REPRODUCIBILITY
    # ============================================================
    page_num += 1
    code_bullets = [
        'Repository: github.com/janedoe/plp-capstone-A-jane-doe (public)',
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
        'Requirements: pandas, numpy, matplotlib, seaborn, scipy, sqlite3, openpyxl, reportlab',
        'Run: pip install -r requirements.txt &amp;&amp; jupyter notebook',
        '',
        'Dashboard: Looker Studio (link in README) — KPIs, trend, breakdowns, filters'
    ]
    elements = [
        Paragraph('Code Walkthrough: Fully Reproducible Pipeline', styles['SlideTitle']),
        Paragraph('Clone → pip install → run notebooks 01→02→03 → identical results', styles['SlideSubtitle']),
        Spacer(1, 3*mm),
    ] + [Paragraph(f'• {b}', styles['BulletText']) if b else Spacer(1, 2*mm) for b in code_bullets]
    story.append(KeepTogether(elements))

    # Build with page callbacks
    def on_page(canvas, doc):
        pn = doc.page
        if pn == 1:
            canvas.saveState()
            canvas.setFillColor(PRIMARY)
            canvas.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
            canvas.restoreState()
        elif pn > 1:
            slide_titles = [
                '',  # 0-index dummy
                '',  # 1 = title page
                'Business Context: The Stakeholder Ask',
                'Data Preparation: Six-Dimension Quality Audit',
                'Finding 1: Extreme Revenue Concentration',
                'Finding 2: Deep Discounts Destroy Unit Economics',
                'Finding 3: Paid Digital Acquires High-AOV But Low-Loyalty Customers',
                'Retention Crisis & Statistical Evidence Summary',
                'Recommendations: Prioritized $1M+ Opportunity',
                'Limitations & 90-Day Action Plan',
                'Code Walkthrough: Fully Reproducible Pipeline',
            ]
            if pn < len(slide_titles):
                header_bar(canvas, doc, slide_titles[pn])
            footer_bar(canvas, doc, pn, total=10)

    doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
    print(f'Slides saved to reports/slides.pdf ({doc.page} pages)')

if __name__ == '__main__':
    build_slides()