# ============================================================
# PROJECT 3: ETL Data Pipeline
# FILE 2: clean.py
# ============================================================
# CLEAN = Part of Transform step
# This file fixes all data quality issues:
#   - Duplicates
#   - Inconsistent text (casing, whitespace)
#   - Invalid numbers (negative prices, zero quantities)
#   - Missing values (nulls)
# ============================================================

import pandas as pd
import numpy as np


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Removes exact duplicate rows. Keeps first occurrence."""
    before = len(df)
    df = df.drop_duplicates(keep='first')
    removed = before - len(df)
    print(f"[CLEAN]   Duplicates removed: {removed:,}  ({before:,} → {len(df):,} rows)")
    return df


def standardise_text(df: pd.DataFrame, columns: list) -> pd.DataFrame:
    """
    Fixes inconsistent text in categorical columns.
    'NORTH', 'north', '  North  ' all become 'North'
    .str.strip() removes spaces at start/end
    .str.title() fixes capitalisation
    """
    for col in columns:
        if col in df.columns:
            df[col] = df[col].str.strip().str.title()
            print(f"[CLEAN]   Text standardised: {col}")
    return df


def fix_invalid_numbers(df: pd.DataFrame, columns: list) -> pd.DataFrame:
    """
    Sets negative or zero values to NaN.
    Prices and quantities should always be positive.
    """
    for col in columns:
        if col in df.columns:
            invalid = (df[col] <= 0).sum()
            df.loc[df[col] <= 0, col] = np.nan
            print(f"[CLEAN]   {col}: {invalid:,} invalid values → NaN")
    return df


def handle_nulls(df: pd.DataFrame) -> pd.DataFrame:
    """
    Handles missing values using the right strategy per column:
    - Drop rows with no CustomerName (row is useless without it)
    - Fill numeric nulls with median (safer than mean vs outliers)
    - Fill text nulls with 'Unknown' (preserve the row)
    """
    # Strategy 1: DROP rows where CustomerName is null
    before = len(df)
    df = df.dropna(subset=['CustomerName'])
    print(f"[CLEAN]   Null CustomerName rows dropped: {before - len(df):,}")

    # Strategy 2: FILL numeric nulls with median
    for col in ['Quantity', 'UnitPrice']:
        if col in df.columns:
            null_count = df[col].isnull().sum()
            median_val = df[col].median()
            df[col] = df[col].fillna(median_val)
            print(f"[CLEAN]   {col}: {null_count:,} nulls filled with median ({median_val})")

    # Strategy 3: FILL text nulls with 'Unknown'
    for col in ['Region', 'Status', 'Product', 'Category']:
        if col in df.columns:
            null_count = df[col].isnull().sum()
            df[col] = df[col].fillna('Unknown')
            if null_count > 0:
                print(f"[CLEAN]   {col}: {null_count:,} nulls filled with 'Unknown'")

    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    MAIN FUNCTION — runs all cleaning steps in correct order.
    Call this from pipeline.py with your raw DataFrame.
    Returns a clean DataFrame ready for transformation.
    """
    print(f"\n[CLEAN]   Starting cleaning — {len(df):,} rows input")
    
    df = df.copy()  # never modify original
    df = remove_duplicates(df)
    df = standardise_text(df, ['CustomerName','Category','Status','Region','Product'])
    df['Email'] = df['Email'].str.strip().str.lower()
    df = fix_invalid_numbers(df, ['Quantity', 'UnitPrice'])
    df = handle_nulls(df)
    
    print(f"[CLEAN]   Cleaning complete — {len(df):,} rows output")
    return df
