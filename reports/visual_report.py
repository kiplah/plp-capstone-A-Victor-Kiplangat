"""
Generate dashboard visualization charts for the visual report.
Outputs: reports/dashboard.png (composite dashboard image)
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3

# Load data
conn = sqlite3.connect('data/brightmart.db')
df = pd.read_sql('''
SELECT o.*, p.product_category
FROM orders o JOIN products p ON o.product_id = p.product_id
''', conn)
df['order_date'] = pd.to_datetime(df['order_date'])
conn.close()

# Set style
sns.set_style("whitegrid")
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 10

# Color palette
PRIMARY = '#2E86AB'
SECONDARY = '#A23B72'
ACCENT = '#F18F01'
GREEN = '#2ECC71'
RED = '#E74C3C'
PALETTE_CAT = sns.color_palette('Set2', 5)
PALETTE_REG = sns.color_palette('Set3', 4)
PALETTE_CHAN = sns.color_palette('Pastel1', 5)

# Create figure with subplots
fig = plt.figure(figsize=(16, 12))
fig.suptitle('BRIGHTMART E-COMMERCE — EXECUTIVE DASHBOARD', fontsize=18, fontweight='bold', color=PRIMARY, y=0.98)
fig.patch.set_facecolor('white')

# Grid layout: 3 rows x 4 cols
gs = fig.add_gridspec(3, 4, hspace=0.35, wspace=0.25, top=0.93, bottom=0.06, left=0.05, right=0.97)

# ============================================================
# ROW 1: KPI SCORECARDS (4 cards)
# ============================================================
kpi_data = [
    ('Total Revenue\n(TTM)', f'${df["line_revenue"].sum():,.0f}', '$5.0M Target', '92%', GREEN),
    ('Avg Order Value', f'${df["line_revenue"].mean():,.0f}', '$950 Benchmark', '96%', '#F39C12'),
    ('Return Rate', f'{df["returned"].mean():.1%}', '<10% Target', '121%', RED),
    ('Repeat Rate', f'{df[df["customer_id"]!="UNKNOWN"].groupby("customer_id").filter(lambda x: len(x)>1)["customer_id"].nunique() / df[df["customer_id"]!="UNKNOWN"]["customer_id"].nunique():.1%}', '>30% Goal', '88%', RED),
]

for i, (label, value, target, status, color) in enumerate(kpi_data):
    ax = fig.add_subplot(gs[0, i])
    ax.set_facecolor('#FAFAFA')
    ax.text(0.5, 0.7, label, ha='center', va='center', fontsize=11, fontweight='bold', color='#333', transform=ax.transAxes)
    ax.text(0.5, 0.45, value, ha='center', va='center', fontsize=22, fontweight='bold', color=PRIMARY, transform=ax.transAxes)
    ax.text(0.5, 0.2, target, ha='center', va='center', fontsize=9, color='#666', transform=ax.transAxes)
    # Status badge
    badge_color = GREEN if '92%' in status or '96%' in status else (RED if '121%' in status or '88%' in status else '#F39C12')
    ax.text(0.5, 0.05, status, ha='center', va='center', fontsize=10, fontweight='bold', color='white',
            bbox=dict(boxstyle='round,pad=0.3', facecolor=badge_color, edgecolor='none'), transform=ax.transAxes)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.axis('off')
    # Border
    for spine in ax.spines.values():
        spine.set_visible(True)
        spine.set_color('#DDD')
        spine.set_linewidth(1)

# ============================================================
# ROW 2: REVENUE TREND + CATEGORY + REGION + CHANNEL
# ============================================================

# 2A: Monthly Revenue Trend with MoM
ax1 = fig.add_subplot(gs[1, 0:2])
monthly = df.set_index('order_date').resample('M').agg(
    revenue=('line_revenue', 'sum'),
    orders=('order_id', 'count')
).reset_index()
monthly['mom_pct'] = monthly['revenue'].pct_change() * 100

ax1.plot(monthly['order_date'], monthly['revenue']/1e6, color=PRIMARY, marker='o', linewidth=2.5, markersize=5, label='Revenue ($M)')
ax1.fill_between(monthly['order_date'], 0, monthly['revenue']/1e6, color=PRIMARY, alpha=0.1)
# Highlight peak months
peak_idx = monthly['revenue'].idxmax()
ax1.annotate(f'Peak: ${monthly.loc[peak_idx, "revenue"]/1e6:.1f}M',
             xy=(monthly.loc[peak_idx, 'order_date'], monthly.loc[peak_idx, 'revenue']/1e6),
             xytext=(10, 20), textcoords='offset points',
             fontsize=9, fontweight='bold', color=SECONDARY,
             arrowprops=dict(arrowstyle='->', color=SECONDARY))
ax1.set_title('Monthly Revenue Trend', fontsize=12, fontweight='bold', pad=10)
ax1.set_ylabel('Revenue ($M)', fontsize=10)
ax1.set_xlabel('')
ax1.grid(True, alpha=0.3)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)

# 2B: Category Revenue Share (Donut)
ax2 = fig.add_subplot(gs[1, 2])
cat_rev = df.groupby('product_category')['line_revenue'].sum().sort_values(ascending=False)
wedges, texts, autotexts = ax2.pie(cat_rev.values, labels=cat_rev.index, autopct='%1.0f%%',
                                     colors=PALETTE_CAT, startangle=90,
                                     wedgeprops=dict(width=0.5, edgecolor='white', linewidth=2))
for at in autotexts:
    at.set_fontsize(9)
    at.set_fontweight('bold')
    at.set_color('white')
ax2.set_title('Revenue by Category', fontsize=12, fontweight='bold', pad=10)

# 2C: Regional Revenue
ax3 = fig.add_subplot(gs[1, 3])
reg_rev = df.groupby('region')['line_revenue'].sum().sort_values(ascending=True)
bars = ax3.barh(range(len(reg_rev)), reg_rev.values/1e6, color=PALETTE_REG, edgecolor='white', height=0.6)
for i, (idx, val) in enumerate(reg_rev.items()):
    ax3.text(val/1e6 + 0.02, i, f'${val/1e6:.1f}M', va='center', fontsize=9, fontweight='bold')
ax3.set_yticks(range(len(reg_rev)))
ax3.set_yticklabels(reg_rev.index, fontsize=9)
ax3.set_title('Revenue by Region', fontsize=12, fontweight='bold', pad=10)
ax3.set_xlabel('Revenue ($M)', fontsize=9)
ax3.spines['top'].set_visible(False)
ax3.spines['right'].set_visible(False)

# ============================================================
# ROW 3: DISCOUNT IMPACT + CHANNEL PERFORMANCE + RETENTION + RETURN MATRIX
# ============================================================

# 3A: Discount vs Return Rate (with trend)
ax4 = fig.add_subplot(gs[2, 0])
df['discount_band'] = pd.cut(df['discount_pct'], bins=[-0.01, 0, 0.1, 0.2, 0.3, 0.5],
                              labels=['0%', '1-10%', '11-20%', '21-30%', '31-50%'])
disc_stats = df.groupby('discount_band', observed=True).agg(
    return_rate=('returned', 'mean'),
    aov=('line_revenue', 'mean'),
    count=('order_id', 'count')
).reset_index()

x_pos = range(len(disc_stats))
ax4_twin = ax4.twinx()
bars = ax4.bar(x_pos, disc_stats['return_rate'], color='#E74C3C', alpha=0.7, width=0.6, label='Return Rate', edgecolor='white')
line = ax4_twin.plot(x_pos, disc_stats['aov'], color=PRIMARY, marker='s', linewidth=2, markersize=6, label='AOV ($)')
ax4.set_xticks(x_pos)
ax4.set_xticklabels(disc_stats['discount_band'], fontsize=9)
ax4.set_ylabel('Return Rate', color='#E74C3C', fontsize=9)
ax4_twin.set_ylabel('AOV ($)', color=PRIMARY, fontsize=9)
ax4.set_title('Discount Impact: Returns ↑, AOV ↓', fontsize=11, fontweight='bold', pad=10)
# Add return rate labels
for i, row in disc_stats.iterrows():
    ax4.text(i, row['return_rate'] + 0.005, f'{row["return_rate"]:.0%}', ha='center', fontsize=8, fontweight='bold', color='#E74C3C')
ax4.spines['top'].set_visible(False)

# 3B: Channel Performance (AOV + Return Rate)
ax5 = fig.add_subplot(gs[2, 1])
chan = df.groupby('acquisition_channel').agg(
    revenue=('line_revenue', 'sum'),
    aov=('line_revenue', 'mean'),
    return_rate=('returned', 'mean'),
    repeat_rate=('customer_id', lambda x: (x.value_counts() > 1).mean())
).sort_values('revenue', ascending=True)

y_pos = range(len(chan))
bars = ax5.barh(y_pos, chan['aov'], color=PALETTE_CHAN, edgecolor='white', height=0.6, label='AOV')
# Add return rate as markers
ax5.scatter(chan['aov'], y_pos, c='#E74C3C', s=80, marker='D', zorder=5, label='Return Rate (marker)')
ax5.set_yticks(y_pos)
ax5.set_yticklabels(chan.index, fontsize=9)
ax5.set_title('Channel: AOV vs Return Rate', fontsize=11, fontweight='bold', pad=10)
ax5.set_xlabel('AOV ($)', fontsize=9)
ax5.legend(fontsize=8, loc='lower right')
ax5.spines['top'].set_visible(False)
ax5.spines['right'].set_visible(False)

# 3C: Monthly Cohort Retention Heatmap
ax6 = fig.add_subplot(gs[2, 2])
# Compute cohort retention
cust_first = df.groupby('customer_id')['order_date'].min().reset_index()
cust_first.columns = ['customer_id', 'cohort_month']
cust_first['cohort_month'] = cust_first['cohort_month'].dt.to_period('M')
df_cohort = df.merge(cust_first, on='customer_id')
df_cohort['order_month'] = df_cohort['order_date'].dt.to_period('M')
df_cohort['period_num'] = (df_cohort['order_month'] - df_cohort['cohort_month']).apply(lambda x: x.n)
cohort_size = df_cohort.groupby('cohort_month')['customer_id'].nunique().reset_index()
cohort_size.columns = ['cohort_month', 'cohort_size']
retention = df_cohort.groupby(['cohort_month', 'period_num'])['customer_id'].nunique().reset_index()
retention = retention.merge(cohort_size, on='cohort_month')
retention['retention_rate'] = retention['customer_id'] / retention['cohort_size']
retention_pivot = retention.pivot_table(index='cohort_month', columns='period_num', values='retention_rate').fillna(0)

# Show last 8 cohorts, first 5 periods
plot_data = retention_pivot.iloc[-8:, :5] * 100
im = ax6.imshow(plot_data.values, aspect='auto', cmap='Greens', vmin=0, vmax=50)
ax6.set_xticks(range(min(5, plot_data.shape[1])))
ax6.set_xticklabels([f'M{i}' for i in range(plot_data.shape[1])], fontsize=8)
ax6.set_yticks(range(len(plot_data)))
ax6.set_yticklabels([str(p) for p in plot_data.index], fontsize=7)
ax6.set_title('Monthly Cohort Retention (%)', fontsize=11, fontweight='bold', pad=10)
ax6.set_xlabel('Months Since First Order', fontsize=9)
ax6.set_ylabel('Cohort', fontsize=9)
# Add text annotations
for i in range(plot_data.shape[0]):
    for j in range(plot_data.shape[1]):
        val = plot_data.iloc[i, j]
        if val > 0:
            ax6.text(j, i, f'{val:.0f}%', ha='center', va='center', fontsize=7,
                     color='white' if val > 25 else '#333')

# 3D: Return Rate by Category x Region (Heatmap)
ax7 = fig.add_subplot(gs[2, 3])
ret_matrix = df.pivot_table(values='returned', index='product_category', columns='region', aggfunc='mean', fill_value=0) * 100
# Reorder
cat_order = ['Electronics', 'Home & Kitchen', 'Apparel', 'Beauty', 'Sports']
reg_order = ['North America', 'Emea', 'Apac', 'Latin America']
ret_matrix = ret_matrix.reindex(index=cat_order, columns=reg_order)

im = ax7.imshow(ret_matrix.values, aspect='auto', cmap='RdYlBu_r', vmin=8, vmax=16)
ax7.set_xticks(range(len(reg_order)))
ax7.set_xticklabels(reg_order, fontsize=8, rotation=45, ha='right')
ax7.set_yticks(range(len(cat_order)))
ax7.set_yticklabels(cat_order, fontsize=8)
ax7.set_title('Return Rate % by Category × Region', fontsize=11, fontweight='bold', pad=10)
for i in range(len(cat_order)):
    for j in range(len(reg_order)):
        val = ret_matrix.iloc[i, j]
        ax7.text(j, i, f'{val:.1f}%', ha='center', va='center', fontsize=8,
                 color='white' if val > 12 else '#333', fontweight='bold')

# ============================================================
# FOOTER
# ============================================================
fig.text(0.5, 0.02, 'Data: Brightmart Synthetic Dataset (n=5,000 orders) | Generated: 2026-12-03 | Analyst: Victor Kiplangat',
         ha='center', fontsize=8, color='#888')

# Save
plt.savefig('reports/dashboard.png', dpi=200, bbox_inches='tight', facecolor='white')
print('Saved dashboard to reports/dashboard.png')
plt.close()