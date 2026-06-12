# ============================================================
# PROJECT 3: ETL Data Pipeline
# FILE 4: load.py
# ============================================================
# LOAD = Step 3 of ETL
# This file saves the clean, transformed data into:
#   1. A SQLite database (like a mini SQL Server)
#   2. A clean CSV file (for Power BI or Excel)
# In real jobs the target would be SQL Server, Azure SQL, etc.
# ============================================================

import pandas as pd
import sqlite3
import os


def load_to_database(df: pd.DataFrame, db_path: str) -> int:
    """
    Loads the clean DataFrame into a SQLite database.
    
    Parameters:
        df      : clean, transformed DataFrame
        db_path : path to the .db file to create/update
    
    Returns:
        Number of rows loaded
    """
    print(f"\n[LOAD]    Loading to database: {db_path}")
    
    # Connect to SQLite database
    # sqlite3.connect creates the file if it doesn't exist
    conn = sqlite3.connect(db_path)
    
    # df.to_sql() writes the DataFrame to a database table
    # name='retail_clean' = the table name in the database
    # if_exists='replace' = delete old table and create fresh
    # index=False = don't write the pandas row numbers as a column
    rows = df.to_sql(
        name       = 'retail_clean',
        con        = conn,
        if_exists  = 'replace',
        index      = False
    )
    
    conn.close()
    
    print(f"[LOAD]    Rows loaded to database: {len(df):,}")
    print(f"[LOAD]    Table: retail_clean")
    return len(df)


def load_to_csv(df: pd.DataFrame, output_path: str) -> None:
    """
    Saves the clean DataFrame to a CSV file.
    This is your output file for Power BI, Excel, or sharing.
    index=False means don't include the row numbers in the file.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"[LOAD]    Clean CSV saved: {output_path}")
    print(f"[LOAD]    Rows: {len(df):,}  |  Columns: {df.shape[1]}")


def load_data(df: pd.DataFrame) -> None:
    """
    MAIN FUNCTION — loads data to both database and CSV.
    Call this from pipeline.py after transform_data().
    """
    print(f"\n[LOAD]    Starting load — {len(df):,} rows to write")
    
    load_to_database(df, 'data/retail_pipeline.db')
    load_to_csv(df,          'data/retail_clean.csv')
    
    print(f"[LOAD]    Load complete")
