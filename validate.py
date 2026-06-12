# ============================================================
# PROJECT 3: ETL Data Pipeline
# FILE 5: validate.py
# ============================================================
# VALIDATE = Quality check AFTER loading
# This is what separates a professional ETL from an amateur one
# We check the loaded data meets quality standards
# Results printed as a PASS/FAIL report
# ============================================================

import pandas as pd
import sqlite3


def validate_data(source_df: pd.DataFrame, db_path: str) -> bool:
    """
    Runs quality checks on the loaded database.
    Compares against the source to verify nothing was lost.
    
    Parameters:
        source_df : the clean DataFrame before loading
        db_path   : path to the database we loaded into
    
    Returns:
        True if all checks pass, False if any fail
    """
    print(f"\n[VALIDATE] Running validation checks...")
    print("=" * 50)
    
    # Read back what was loaded into the database
    conn   = sqlite3.connect(db_path)
    loaded = pd.read_sql("SELECT * FROM retail_clean", conn)
    conn.close()
    
    checks = []  # list to track pass/fail for each check
    
    # --------------------------------------------------------
    # CHECK 1: Row count matches
    # The number of rows loaded should equal rows we sent
    # --------------------------------------------------------
    source_rows = len(source_df)
    loaded_rows = len(loaded)
    passed      = source_rows == loaded_rows
    checks.append(passed)
    status = "✓ PASS" if passed else "✗ FAIL"
    print(f"{status} | Row count: source={source_rows:,}  loaded={loaded_rows:,}")

    # --------------------------------------------------------
    # CHECK 2: No nulls in critical columns
    # CustomerID and OrderID must never be null
    # --------------------------------------------------------
    for col in ['CustomerID', 'OrderID']:
        null_count = loaded[col].isnull().sum()
        passed     = null_count == 0
        checks.append(passed)
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status} | No nulls in {col}: {null_count} nulls found")

    # --------------------------------------------------------
    # CHECK 3: Revenue is always positive
    # Negative revenue means something went wrong in transform
    # --------------------------------------------------------
    negative_rev = (loaded['Revenue'] <= 0).sum()
    passed       = negative_rev == 0
    checks.append(passed)
    status = "✓ PASS" if passed else "✗ FAIL"
    print(f"{status} | Revenue always positive: {negative_rev} negative values")

    # --------------------------------------------------------
    # CHECK 4: No duplicate OrderIDs
    # Each order should appear exactly once
    # --------------------------------------------------------
    duplicate_orders = loaded['OrderID'].duplicated().sum()
    passed           = duplicate_orders == 0
    checks.append(passed)
    status = "✓ PASS" if passed else "✗ FAIL"
    print(f"{status} | No duplicate OrderIDs: {duplicate_orders} duplicates found")

    # --------------------------------------------------------
    # CHECK 5: Revenue column exists and has correct values
    # --------------------------------------------------------
    source_total = round(source_df['Revenue'].sum(), 0)
    loaded_total = round(loaded['Revenue'].sum(), 0)
    passed       = source_total == loaded_total
    checks.append(passed)
    status = "✓ PASS" if passed else "✗ FAIL"
    print(f"{status} | Revenue total matches: £{source_total:,.0f} vs £{loaded_total:,.0f}")

    # --------------------------------------------------------
    # SUMMARY
    # --------------------------------------------------------
    print("=" * 50)
    total    = len(checks)
    passed_n = sum(checks)
    
    if all(checks):
        print(f"[VALIDATE] ALL {total}/{total} CHECKS PASSED ✓")
        print(f"[VALIDATE] Data quality: GOOD — safe to use downstream")
    else:
        print(f"[VALIDATE] {passed_n}/{total} CHECKS PASSED")
        print(f"[VALIDATE] WARNING: {total - passed_n} check(s) failed — investigate before use")
    
    return all(checks)
