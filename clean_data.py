"""
clean_data.py
-------------
Cleans data/raw/ai_job_market_raw.csv and writes data/processed/ai_job_market_clean.csv
Steps: drop duplicates, impute missing salaries (median by industry+role),
enforce dtypes, clip out-of-range scores, add derived columns.
"""

import pandas as pd
import numpy as np

RAW_PATH = "/home/claude/AI-Global-Job-Market-Analysis/data/raw/ai_job_market_raw.csv"
OUT_PATH = "/home/claude/AI-Global-Job-Market-Analysis/data/processed/ai_job_market_clean.csv"

df = pd.read_csv(RAW_PATH)
n_start = len(df)

# 1. Drop exact duplicates
df = df.drop_duplicates(subset=[c for c in df.columns if c != "record_id"])
n_after_dedup = len(df)

# 2. Impute missing salaries using median salary for same industry+job_role
df["avg_salary_usd"] = df.groupby(["industry", "job_role"])["avg_salary_usd"].transform(
    lambda s: s.fillna(s.median())
)
df["avg_salary_usd"] = df["avg_salary_usd"].fillna(df["avg_salary_usd"].median())

# 3. Clip scores to valid [0,1] ranges defensively
df["ai_adoption_score"] = df["ai_adoption_score"].clip(0, 1)
df["automation_risk"] = df["automation_risk"].clip(0, 1)

# 4. Enforce dtypes
df["year"] = df["year"].astype(int)
df["avg_salary_usd"] = df["avg_salary_usd"].round(0).astype(int)

# 5. Derived columns
df["risk_band"] = pd.cut(
    df["automation_risk"], bins=[0, 0.33, 0.66, 1.0],
    labels=["Low Risk", "Medium Risk", "High Risk"]
)
df["ai_exposure_band"] = pd.cut(
    df["ai_adoption_score"], bins=[0, 0.33, 0.66, 1.0],
    labels=["Low Exposure", "Medium Exposure", "High Exposure"]
)

# Re-sequence a clean record_id
df = df.reset_index(drop=True)
df["record_id"] = df.index + 1

df.to_csv(OUT_PATH, index=False)

print(f"Rows before: {n_start:,} | after dedup: {n_after_dedup:,} | final: {len(df):,}")
print(f"Missing salaries remaining: {df['avg_salary_usd'].isna().sum()}")
print(f"Saved -> {OUT_PATH}")
