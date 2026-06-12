# ============================================================
# PROJECT 3: ETL Data Pipeline
# FILE 3: transform.py
# ============================================================
# TRANSFORM = Step 2 of ETL
# This file adds new calculated columns (feature engineering)
# These columns don't exist in the source — we create them
# from existing data to make the data more useful for analysis
# ============================================================

import pandas as pd


def add_revenue(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculates Revenue = Quantity × UnitPrice
    This is the most important derived column in retail data.
    .round(2) rounds to 2 decimal places (pence)
    """
    df['Revenue'] = (df['Quantity'] * df['UnitPrice']).round(2)
    print(f"[TRANSFORM] Revenue column added (Quantity × UnitPrice)")
    return df


def add_date_parts(df: pd.DataFrame) -> pd.DataFrame:
    """
    Extracts useful date parts from OrderDate.
    These are needed for any time-based analysis in Power BI or SQL.
    .dt. is how you access date functions in pandas
    """
    df['OrderYear']    = df['OrderDate'].dt.year
    df['OrderMonth']   = df['OrderDate'].dt.month
    df['OrderQuarter'] = df['OrderDate'].dt.quarter
    df['OrderDayName'] = df['OrderDate'].dt.day_name()
    df['OrderMonthName'] = df['OrderDate'].dt.month_name()
    print(f"[TRANSFORM] Date parts added: Year, Month, Quarter, DayName, MonthName")
    return df


def add_spend_tier(df: pd.DataFrame) -> pd.DataFrame:
    """
    Segments each order into a spend tier using pd.cut().
    pd.cut() splits a continuous number into categories (bins).
    bins  = the boundary values for each category
    labels = the name for each bin
    This is customer segmentation without any machine learning.
    """
    df['SpendTier'] = pd.cut(
        df['Revenue'],
        bins   = [0, 100, 500, 1000, float('inf')],
        labels = ['Low', 'Medium', 'High', 'Premium'],
        include_lowest = True
    )
    
    # Show distribution of spend tiers
    tier_counts = df['SpendTier'].value_counts()
    print(f"[TRANSFORM] SpendTier added:")
    for tier, count in tier_counts.items():
        print(f"            {tier}: {count:,} orders")
    
    return df


def add_profit(df: pd.DataFrame, margin: float = 0.35) -> pd.DataFrame:
    """
    Estimates profit using a margin percentage.
    In real jobs this would come from a cost table in the database.
    Here we estimate profit = Revenue × margin (35% default)
    """
    df['EstimatedProfit'] = (df['Revenue'] * margin).round(2)
    print(f"[TRANSFORM] EstimatedProfit added (margin: {margin*100:.0f}%)")
    return df


def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    MAIN FUNCTION — runs all transformation steps.
    Call this from pipeline.py after clean_data().
    Returns an enriched DataFrame ready for loading.
    """
    print(f"\n[TRANSFORM] Starting transformation — {len(df):,} rows input")
    
    df = add_revenue(df)
    df = add_date_parts(df)
    df = add_spend_tier(df)
    df = add_profit(df)
    
    print(f"[TRANSFORM] Transformation complete — {df.shape[1]} columns total")
    return df
