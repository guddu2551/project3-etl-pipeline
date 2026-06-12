# ============================================================
# PROJECT 3: ETL Data Pipeline
# FILE 6: pipeline.py — THE MAIN FILE
# ============================================================
# This is the orchestrator — it runs all steps in order:
#   EXTRACT → CLEAN → TRANSFORM → LOAD → VALIDATE
#
# HOW TO RUN:
#   python pipeline.py
#
# This is the only file you need to run — it calls all others
# ============================================================

import os
import time
import pandas as pd
from datetime import datetime

# Import our own modules — each file we created
from extract   import extract_from_csv
from clean     import clean_data
from transform import transform_data
from load      import load_data
from validate  import validate_data

# ============================================================
# SETUP
# ============================================================
os.makedirs('data', exist_ok=True)
os.makedirs('logs', exist_ok=True)

# Record start time — we log how long the pipeline takes
start_time = time.time()
run_time   = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

print("=" * 55)
print("ETL PIPELINE STARTING")
print(f"Run time: {run_time}")
print("=" * 55)

# ============================================================
# STEP 1: EXTRACT
# ============================================================
# Read raw data from source CSV
raw_df = extract_from_csv('data/retail_raw.csv')
rows_extracted = len(raw_df)

# ============================================================
# STEP 2: CLEAN
# ============================================================
# Fix all data quality issues
clean_df = clean_data(raw_df)
rows_after_clean = len(clean_df)

# ============================================================
# STEP 3: TRANSFORM
# ============================================================
# Add calculated columns
transformed_df = transform_data(clean_df)

# ============================================================
# STEP 4: LOAD
# ============================================================
# Save to database and CSV
load_data(transformed_df)
rows_loaded = len(transformed_df)

# ============================================================
# STEP 5: VALIDATE
# ============================================================
# Check everything loaded correctly
all_passed = validate_data(transformed_df, 'data/retail_pipeline.db')

# ============================================================
# LOG THE RUN
# ============================================================
# Save a log of every pipeline run
# In real jobs this is essential for audit trails
elapsed = round(time.time() - start_time, 2)

log_entry = (
    f"run_time={run_time} | "
    f"rows_extracted={rows_extracted} | "
    f"rows_after_clean={rows_after_clean} | "
    f"rows_loaded={rows_loaded} | "
    f"rows_rejected={rows_extracted - rows_loaded} | "
    f"validation={'PASSED' if all_passed else 'FAILED'} | "
    f"duration_seconds={elapsed}\n"
)

with open('logs/pipeline_log.txt', 'a') as f:
    f.write(log_entry)

# ============================================================
# FINAL SUMMARY
# ============================================================
print("\n" + "=" * 55)
print("ETL PIPELINE COMPLETE")
print("=" * 55)
print(f"Rows extracted:  {rows_extracted:,}")
print(f"Rows cleaned:    {rows_after_clean:,}")
print(f"Rows loaded:     {rows_loaded:,}")
print(f"Rows rejected:   {rows_extracted - rows_loaded:,}")
print(f"Validation:      {'✓ PASSED' if all_passed else '✗ FAILED'}")
print(f"Duration:        {elapsed}s")
print(f"\nOutputs:")
print(f"  Database → data/retail_pipeline.db")
print(f"  CSV      → data/retail_clean.csv")
print(f"  Log      → logs/pipeline_log.txt")
