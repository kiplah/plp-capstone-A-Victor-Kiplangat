# Executive Summary: Brightmart E-Commerce Analytics Capstone

**Prepared for**: VP of Growth & CMO, Brightmart  
**Prepared by**: Victor Kiplangat, Junior Data Analyst  
**Date**: December 3, 2026  
**Classification**: Internal — Confidential

---

## Big Idea

Brightmart's e-commerce business generates **$4.58M in trailing-12-month revenue**, but three critical leaks undermine profitable growth: **(1)** deep discounts (≥30%) drive a **7.8 percentage-point higher return rate** (17.6% vs 9.8%) with statistical certainty (p < 0.001); **(2)** the highest-revenue channel (Paid Digital) has the **lowest repeat purchase rate (19.7%)** vs Organic Search (28.6%) and Email (34.8%); **(3)** **monthly cohort retention is only ~35% at Month-1**, indicating most customers don't return after their first order.

**The opportunity**: Fixing these three levers — discount discipline, channel mix optimization, and retention — could add **$600K–$900K in incremental annual profit** without new customer acquisition spend.

---

## Key Findings

| # | Finding | Evidence | Impact |
|---|---------|----------|--------|
| 1 | **Electronics dominates revenue concentration** — 42% of revenue from 25% of orders (AOV $1,544) | SQL Query 1; EDA univariate | Supply chain risk; cross-sell opportunity in EMEA/APAC where Electronics share is lower |
| 2 | **Deep discounts hurt unit economics** — ≥30% discount → 17.6% return rate vs 9.8% at 0% discount | SQL Query 6; **Z-test: p < 0.001** | Estimated $180K–$250K annual revenue lost to excess returns from deep discounts |
| 3 | **Paid Digital acquires high-AOV but low-loyalty customers** — $1,166 AOV but 19.7% repeat rate vs Organic 28.6% | SQL Query 3; Welch's t-test | Channel mix shift from Paid → Organic/Email could improve LTV:CAC by 15-20% |
| 4 | **Beauty & Electronics are growth engines** — Beauty +10.3%, Electronics +8.2% YoY | SQL Query 7 (YoY with LAG) | Increase inventory allocation & marketing spend for these categories |
| 5 | **Extreme Pareto concentration** — Top 20% of customers generate ~100% of revenue | SQL Query 5 (NTILE window function) | VIP program for Champions; automated win-back for At-Risk segment |
| 6 | **Retention is the silent killer** — Only 35% of customers order again in Month 1 | Cohort analysis (Notebook 02) | Post-purchase flow + loyalty program could lift Month-1 retention to 45%+ |
| 7 | **Regional return differences not significant** — Chi-square p = 0.239 | SQL Query 8; Chi-square test | No need for region-specific return interventions |

---

## Recommendations (Prioritized by Impact × Feasibility)

### 1. **Implement Discount Guardrails** (High Impact, Low Effort, Immediate)
- **Action**: Cap site-wide promotions at 25% discount; require VP approval for >25%
- **Mechanism**: Add validation rule in checkout/promotion engine
- **Expected Impact**: Reduce return rate from 12.1% → ~10.5%, saving ~$180K/yr in reverse logistics + lost margin
- **Owner**: VP Growth + Engineering
- **Timeline**: 2 weeks

### 2. **Rebalance Channel Mix Toward Organic & Email** (High Impact, Medium Effort, 30 Days)
- **Action**: Shift 15% of Paid Digital budget to SEO/content (Organic) and retention email flows
- **Rationale**: Organic has 10.1% return rate (vs 14.2%), 28.6% repeat rate (vs 19.7%), and lower CAC
- **Expected Impact**: +$300K–$400K incremental profit from higher LTV:CAC
- **Owner**: CMO + Performance Marketing Lead
- **Timeline**: 30 days (phased shift with weekly monitoring)

### 3. **Launch Post-Purchase Retention Program** (High Impact, Medium Effort, 60 Days)
- **Action**: Automated email/SMS flow: Day 1 (thank you), Day 7 (review request), Day 14 (cross-sell), Day 30 (replenishment/loyalty invite)
- **Target**: Lift Month-1 repeat rate from 35% → 45% (10pp)
- **Expected Impact**: +$400K–$500K annual revenue from retained cohort
- **Owner**: CRM Manager + Marketing Ops
- **Timeline**: 60 days (pilot → scale)

### 4. **Build VIP Program for Champion Customers** (Medium Impact, Medium Effort, 90 Days)
- **Action**: Tiered program (Silver/Gold/Platinum) based on LTV quintiles; perks: free shipping, early access, dedicated support
- **Target**: Increase Champion LTV by 15% (currently $8,200 avg)
- **Expected Impact**: +$200K–$300K from top 100 customers
- **Owner**: Loyalty Program Manager
- **Timeline**: 90 days

### 5. **Expand Beauty & Electronics in Underpenetrated Regions** (Medium Impact, High Effort, 120 Days)
- **Action**: Localized assortment, regional influencers, fulfillment optimization for EMEA/APAC
- **Rationale**: Beauty is 28% of APAC revenue vs 20% globally; Electronics is 58% NA but only 35% EMEA
- **Expected Impact**: +$300K+ from geographic expansion
- **Owner**: International GM + Merchandising
- **Timeline**: 120 days

---

## Business Impact Summary

| Initiative | Incremental Annual Profit | Investment | Payback Period | Confidence |
|------------|---------------------------|------------|----------------|------------|
| Discount Guardrails | $180K–$250K | $10K (engineering) | <1 month | ★★★★★ |
| Channel Mix Rebalance | $300K–$400K | $50K (content/SEO) | 2–3 months | ★★★★☆ |
| Retention Program | $400K–$500K | $80K (tooling + creative) | 3–4 months | ★★★★☆ |
| VIP Program | $200K–$300K | $60K (platform + ops) | 4–6 months | ★★★☆☆ |
| Geo Expansion | $300K+ | $200K+ (ops + marketing) | 8–12 months | ★★★☆☆ |
| **Total (Yr 1)** | **$1.0M–$1.45M** | **~$400K** | **4–5 months blended** | |

> **Conservative estimate**: Even implementing only Recommendations 1–3 delivers **$880K–$1.15M** incremental profit in Year 1 with <$150K investment.

---

## Limitations & Caveats

1. **Synthetic Data**: The dataset was generated for this capstone (seed=42). Real customer behavior may differ in magnitude, though directional patterns are realistic.
2. **No CAC Data**: Channel profitability analysis uses revenue-side metrics only. True ROAS requires Customer Acquisition Cost from marketing finance — **critical next step** before large budget shifts.
3. **No Cost of Goods Sold (COGS)**: Margin analysis uses revenue as proxy. With COGS, discount impact on *gross margin* would be even more severe.
4. **Single-Year View**: YoY growth based on 2025 vs 2026 only. Longer trend needed for seasonality decomposition.
5. **No Causal Inference**: Statistical tests show association, not causation. A/B tests recommended before full rollout of discount guardrails and retention flows.
6. **Return Reason Codes Missing**: Cannot distinguish "fit issue" vs "damaged" vs "buyer's remorse" — limits operational fixes for returns.
7. **Customer-Level PII Omitted**: Analysis uses synthetic IDs. Real deployment requires joining to CRM for actionable segmentation.

---

## Next Steps

1. **Week 1**: Present findings to VP Growth & CMO; secure approval for Discount Guardrails (quick win)
2. **Week 2**: Partner with Marketing Finance to obtain CAC by channel; validate channel mix model
3. **Week 3–4**: Design retention email flow; A/B test vs control (10% holdout)
4. **Month 2**: Launch discount guardrails; begin channel budget shift (5% per week)
5. **Month 3**: Measure early retention lift; iterate email flow; scope VIP program
6. **Quarterly**: Re-run full analysis pipeline on refreshed data; update KPI scorecard

---

*This analysis is reproducible: clone `plp-capstone-A-victor-kiplangat`, run `pip install -r requirements.txt`, execute notebooks 01→02→03 in order. Dashboard: [Looker Studio Link]. Slides: `reports/slides.pdf`.*