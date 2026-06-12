# ETL Data Pipeline — Extract, Clean, Transform, Load

A modular ETL pipeline built in Python that processes raw retail data through
5 stages: **Extract → Clean → Transform → Load → Validate**

---

## Pipeline Architecture

```
retail_raw.csv
      ↓
  [EXTRACT]    extract.py   — reads source CSV
      ↓
  [CLEAN]      clean.py     — removes duplicates, fixes nulls, standardises text
      ↓
  [TRANSFORM]  transform.py — adds Revenue, date parts, spend tier, profit
      ↓
  [LOAD]       load.py      — saves to SQLite database + clean CSV
      ↓
  [VALIDATE]   validate.py  — runs 5 quality checks, prints PASS/FAIL report
      ↓
retail_pipeline.db + retail_clean.csv + pipeline_log.txt
```

---

## Data Quality Issues Fixed

| Issue | Records Affected | Fix Applied |
|-------|-----------------|-------------|
| Duplicate rows | 20 rows | Removed — kept first occurrence |
| Inconsistent casing | All text columns | Standardised to Title Case |
| Negative quantities | ~15 rows | Set to NaN → filled with median |
| Zero prices | ~10 rows | Set to NaN → filled with median |
| Null CustomerName | ~30 rows | Rows dropped |
| Null Region/Status | ~25 rows | Filled with 'Unknown' |

---

## Columns Added in Transform

| Column | Formula | Purpose |
|--------|---------|---------|
| Revenue | Quantity × UnitPrice | Core business metric |
| OrderYear | From OrderDate | Time analysis |
| OrderMonth | From OrderDate | Time analysis |
| OrderQuarter | From OrderDate | Quarterly reporting |
| OrderDayName | From OrderDate | Day-of-week analysis |
| SpendTier | pd.cut on Revenue | Customer segmentation |
| EstimatedProfit | Revenue × 35% | Profitability analysis |

---

## Validation Results

All 5 checks pass on clean data:
- ✓ Row count matches source
- ✓ No nulls in CustomerID or OrderID
- ✓ Revenue always positive
- ✓ No duplicate OrderIDs
- ✓ Revenue total matches source

---

## How to Run

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/project3-etl-pipeline

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the full pipeline (one command)
python pipeline.py
```

---

## Project Structure

```
project3-etl-pipeline/
│
├── data/
│   ├── retail_raw.csv          # Source data (input)
│   ├── retail_clean.csv        # Clean output (auto-created)
│   └── retail_pipeline.db      # SQLite database (auto-created)
│
├── logs/
│   └── pipeline_log.txt        # Run history (auto-created)
│
├── extract.py                  # Step 1: Read source data
├── clean.py                    # Step 2: Fix data quality issues
├── transform.py                # Step 3: Add calculated columns
├── load.py                     # Step 4: Save to database + CSV
├── validate.py                 # Step 5: Quality checks
├── pipeline.py                 # Orchestrator — run this
├── requirements.txt
└── README.md
```

---

## Tools Used

| Tool | Purpose |
|------|---------|
| Python 3.13 | Programming language |
| Pandas | Data cleaning and transformation |
| SQLite | Target database |
| os / datetime / time | Logging and file management |

---

*Part of my Data Analyst portfolio — demonstrating ETL pipeline development, data quality management, and modular Python programming.*
