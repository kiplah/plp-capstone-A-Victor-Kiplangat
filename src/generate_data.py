import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_raw_data():
    np.random.seed(42)
    n_rows = 5000

    order_ids = [f"ORD-{10000 + i}" for i in range(n_rows)]
    customer_ids = [f"CUST-{np.random.randint(1000, 1500)}" for i in range(n_rows)]

    # Introduce some duplicates and missing customer IDs
    for i in range(50):
        customer_ids[np.random.randint(0, n_rows)] = np.nan

    start_date = datetime(2025, 1, 1)
    dates = [start_date + timedelta(days=int(np.random.randint(0, 720)), hours=int(np.random.randint(0, 24))) for _ in range(n_rows)]

    categories = ['Electronics', 'Home & Kitchen', 'Apparel', 'Beauty', 'Sports']
    category_weights = [0.25, 0.30, 0.20, 0.15, 0.10]
    assigned_categories = np.random.choice(categories, size=n_rows, p=category_weights)

    # Unit prices and quantities with some anomalies (negative prices, zeroes, outliers)
    unit_prices = []
    quantities = []
    for cat in assigned_categories:
        if cat == 'Electronics':
            p = np.random.normal(150, 40)
        elif cat == 'Home & Kitchen':
            p = np.random.normal(60, 20)
        elif cat == 'Apparel':
            p = np.random.normal(35, 10)
        elif cat == 'Beauty':
            p = np.random.normal(25, 8)
        else:
            p = np.random.normal(50, 15)
        unit_prices.append(max(2.0, round(p, 2)))
        quantities.append(int(np.random.choice([1, 1, 2, 2, 3, 4, 5, 10, 20], p=[0.3, 0.2, 0.2, 0.1, 0.1, 0.04, 0.03, 0.02, 0.01])))

    # Introduce dirty price values (negative or extreme outliers)
    for i in range(20):
        idx = np.random.randint(0, n_rows)
        unit_prices[idx] = -abs(unit_prices[idx]) if i % 2 == 0 else unit_prices[idx] * 50

    discount_pcts = np.random.choice([0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.50], size=n_rows, p=[0.4, 0.2, 0.15, 0.1, 0.05, 0.05, 0.05])

    regions = ['North America', 'EMEA', 'APAC', 'Latin America']
    assigned_regions = np.random.choice(regions, size=n_rows, p=[0.45, 0.25, 0.20, 0.10])

    channels = ['Organic Search', 'Paid Digital', 'Email Campaign', 'Social Media', 'Direct']
    assigned_channels = np.random.choice(channels, size=n_rows, p=[0.35, 0.30, 0.15, 0.12, 0.08])

    customer_names = [f"Customer_{np.random.randint(1000, 1500)}" for _ in range(n_rows)]
    customer_emails = [f"user_{np.random.randint(1000, 1500)}@example.com" for _ in range(n_rows)]

    # Introduce whitespace in categories and regions
    assigned_categories_dirty = [c + " " if i % 7 == 0 else c for i, c in enumerate(assigned_categories)]
    assigned_regions_dirty = [r + "  " if i % 11 == 0 else r for i, r in enumerate(assigned_regions)]

    df = pd.DataFrame({
        'order_id': order_ids,
        'customer_id': customer_ids,
        'customer_name': customer_names,
        'customer_email': customer_emails,
        'order_date': [d.strftime('%Y-%m-%d %H:%M:%S') for d in dates],
        'product_category': assigned_categories_dirty,
        'unit_price': unit_prices,
        'quantity': quantities,
        'discount_pct': discount_pcts,
        'region': assigned_regions_dirty,
        'acquisition_channel': assigned_channels,
        'returned': np.random.choice([0, 1], size=n_rows, p=[0.88, 0.12])
    })

    # Introduce explicit duplicate rows
    df = pd.concat([df, df.iloc[:30]], ignore_index=True)

    # Save raw data
    import os
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/raw_retail_transactions.csv', index=False)
    print("Generated raw dataset with", len(df), "rows.")

if __name__ == '__main__':
    generate_raw_data()
