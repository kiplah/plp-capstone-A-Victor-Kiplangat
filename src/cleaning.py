"""
Reusable cleaning pipeline for the Brightmart retail dataset.
Returns a cleaned DataFrame and a cleaning log (dict) describing every transformation.
"""
import pandas as pd
import numpy as np


def clean_retail_data(raw_path: str) -> tuple[pd.DataFrame, dict]:
    """
    Load raw CSV and apply the full cleaning pipeline.

    Parameters
    ----------
    raw_path : str
        Path to the raw CSV file.

    Returns
    -------
    tuple[pd.DataFrame, dict]
        (clean_df, cleaning_log) where clean_df is the cleaned DataFrame
        and cleaning_log is a dict with keys for each cleaning step.
    """
    log = {
        "initial_rows": 0,
        "steps": [],
        "final_rows": 0,
        "issues_found": {}
    }

    # 1. Load raw data
    df = pd.read_csv(raw_path)
    log["initial_rows"] = len(df)

    # Track original column types
    log["steps"].append({
        "step": "load",
        "description": "Loaded raw CSV",
        "rows_before": log["initial_rows"],
        "rows_after": len(df),
        "columns": list(df.columns)
    })

    # 2. Remove exact duplicate rows
    dup_count = df.duplicated().sum()
    df = df.drop_duplicates()
    log["steps"].append({
        "step": "remove_exact_duplicates",
        "description": "Dropped exact duplicate rows",
        "rows_removed": int(dup_count),
        "rows_before": log["initial_rows"],
        "rows_after": len(df)
    })
    log["issues_found"]["exact_duplicates"] = int(dup_count)

    # 3. Handle missing customer_id FIRST (before stripping, which converts NaN to 'nan')
    missing_cust = df['customer_id'].isna().sum()
    df['customer_id'] = df['customer_id'].fillna('UNKNOWN')
    log["steps"].append({
        "step": "impute_missing_customer_id",
        "description": "Imputed missing customer_id with 'UNKNOWN'",
        "count": int(missing_cust)
    })
    log["issues_found"]["missing_customer_id"] = int(missing_cust)

    # 4. Strip whitespace from string columns
    str_cols = df.select_dtypes(include=['object']).columns
    for col in str_cols:
        df[col] = df[col].astype(str).str.strip()
    log["steps"].append({
        "step": "strip_whitespace",
        "description": "Stripped leading/trailing whitespace from string columns",
        "columns_affected": list(str_cols)
    })
    log["steps"].append({
        "step": "impute_missing_customer_id",
        "description": "Imputed missing customer_id with 'UNKNOWN'",
        "count": int(missing_cust)
    })
    log["issues_found"]["missing_customer_id"] = int(missing_cust)

    # 5. Fix unit_price: negative -> absolute, extreme outliers cap at 99th percentile
    neg_prices = (df['unit_price'] < 0).sum()
    df.loc[df['unit_price'] < 0, 'unit_price'] = df.loc[df['unit_price'] < 0, 'unit_price'].abs()
    p99 = df['unit_price'].quantile(0.99)
    outlier_count = (df['unit_price'] > p99).sum()
    df.loc[df['unit_price'] > p99, 'unit_price'] = p99
    log["steps"].append({
        "step": "fix_unit_price",
        "description": "Fixed negative prices and capped outliers at 99th percentile",
        "negative_prices_fixed": int(neg_prices),
        "outliers_capped": int(outlier_count),
        "p99_threshold": round(p99, 2)
    })
    log["issues_found"]["negative_prices"] = int(neg_prices)
    log["issues_found"]["price_outliers"] = int(outlier_count)

    # 6. Parse order_date to datetime
    df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
    bad_dates = df['order_date'].isna().sum()
    df = df.dropna(subset=['order_date'])
    log["steps"].append({
        "step": "parse_dates",
        "description": "Parsed order_date to datetime; dropped rows with unparseable dates",
        "rows_removed": int(bad_dates),
        "rows_before": len(df) + int(bad_dates),
        "rows_after": len(df)
    })
    log["issues_found"]["unparseable_dates"] = int(bad_dates)

    # 7. Standardize category and region (capitalization, remove extra spaces already done)
    df['product_category'] = df['product_category'].str.title()
    df['region'] = df['region'].str.title()
    df['acquisition_channel'] = df['acquisition_channel'].str.title()
    log["steps"].append({
        "step": "standardize_categoricals",
        "description": "Applied title case to categorical columns",
        "categories": df['product_category'].unique().tolist(),
        "regions": df['region'].unique().tolist(),
        "channels": df['acquisition_channel'].unique().tolist()
    })

    # 8. Compute derived fields
    df['line_revenue'] = df['unit_price'] * df['quantity'] * (1 - df['discount_pct'])
    df['order_year'] = df['order_date'].dt.year
    df['order_month'] = df['order_date'].dt.month
    df['order_quarter'] = df['order_date'].dt.quarter
    df['order_dayofweek'] = df['order_date'].dt.dayofweek  # 0=Monday
    log["steps"].append({
        "step": "add_derived_fields",
        "description": "Added line_revenue, order_year, order_month, order_quarter, order_dayofweek"
    })

    # 9. Flag potential data quality issues (for audit, not removal)
    df['price_per_unit_flag'] = np.where(df['unit_price'] > 500, 'high', 'normal')
    df['quantity_flag'] = np.where(df['quantity'] > 10, 'bulk', 'normal')
    df['discount_flag'] = np.where(df['discount_pct'] > 0.3, 'high_discount', 'normal')
    log["steps"].append({
        "step": "add_quality_flags",
        "description": "Added quality flag columns for high price, bulk quantity, high discount"
    })

    log["final_rows"] = len(df)
    log["steps"].append({
        "step": "complete",
        "description": "Cleaning pipeline completed",
        "final_rows": len(df),
        "total_rows_removed": log["initial_rows"] - len(df)
    })

    return df, log


def save_clean_data(df: pd.DataFrame, log: dict, csv_path: str = 'data/clean_retail_transactions.csv',
                    log_path: str = 'data/cleaning_log.json') -> None:
    """Save cleaned data and cleaning log."""
    import os, json
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)
    df.to_csv(csv_path, index=False)
    with open(log_path, 'w') as f:
        json.dump(log, f, indent=2, default=str)
    print(f"Saved clean data to {csv_path} ({len(df)} rows)")
    print(f"Saved cleaning log to {log_path}")


if __name__ == '__main__':
    clean_df, log = clean_retail_data('data/raw_retail_transactions.csv')
    save_clean_data(clean_df, log)