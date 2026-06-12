# ============================================================
# PROJECT 3: ETL Data Pipeline
# FILE 1: extract.py
# ============================================================
# EXTRACT = Step 1 of ETL
# This file's only job: read raw data from the source
# In real jobs the source could be SQL Server, CSV, API, Excel
# Here we use CSV — same logic applies to all sources
# ============================================================

import pandas as pd
import os

def extract_from_csv(filepath: str) -> pd.DataFrame:
    """
    Reads raw CSV file and returns a DataFrame.
    
    Parameters:
        filepath: path to the CSV file
    
    Returns:
        Raw DataFrame — unclean, untouched, exactly as source
    """
    
    # Check the file exists before trying to read it
    # This gives a clear error message instead of a confusing crash
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Source file not found: {filepath}")
    
    print(f"[EXTRACT] Reading source file: {filepath}")
    
    # pd.read_csv reads the file into a DataFrame
    # parse_dates tells pandas which columns contain dates
    df = pd.read_csv(filepath, parse_dates=['OrderDate'])
    
    print(f"[EXTRACT] Rows extracted: {len(df):,}")
    print(f"[EXTRACT] Columns: {list(df.columns)}")
    
    return df
