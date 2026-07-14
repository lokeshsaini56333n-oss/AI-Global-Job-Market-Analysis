"""
generate_data.py
----------------
Generates a realistic SYNTHETIC dataset simulating global AI impact on jobs.
This is not real survey data -- it's built from plausible ranges/relationships
(e.g. higher automation risk roles skew to lower salaries and higher AI exposure)
so that the rest of the project (notebooks, dashboard, Excel workbook) has
something real to compute on. Swap this file out for a real dataset later
by keeping the same column names.

Output: data/raw/ai_job_market_raw.csv
"""

import numpy as np
import pandas as pd

np.random.seed(42)

# ---------------------------------------------------------------------------
# Reference lists
# ---------------------------------------------------------------------------
COUNTRIES = [
    "United States", "India", "United Kingdom", "Germany", "France", "Canada",
    "Australia", "Japan", "China", "Brazil", "Singapore", "Netherlands",
    "South Korea", "Sweden", "UAE", "Mexico", "South Africa", "Spain",
    "Italy", "Indonesia",
]

INDUSTRIES = [
    "Information Technology", "Finance", "Healthcare", "Manufacturing",
    "Education", "Marketing", "Retail", "Consulting", "Logistics", "Energy",
]

JOB_ROLES = {
    "Information Technology": [
        ("Software Engineer", 0.25), ("Data Scientist", 0.20), ("AI Engineer", 0.15),
        ("QA Tester", 0.55), ("IT Support", 0.60), ("DevOps Engineer", 0.30),
    ],
    "Finance": [
        ("Financial Analyst", 0.45), ("Accountant", 0.65), ("Investment Banker", 0.30),
        ("Risk Manager", 0.35), ("Bookkeeper", 0.80),
    ],
    "Healthcare": [
        ("Registered Nurse", 0.15), ("Physician", 0.10), ("Medical Coder", 0.70),
        ("Radiologist", 0.35), ("Healthcare Admin", 0.55),
    ],
    "Manufacturing": [
        ("Assembly Line Worker", 0.85), ("Quality Inspector", 0.60),
        ("Plant Manager", 0.25), ("Industrial Engineer", 0.35),
    ],
    "Education": [
        ("Teacher", 0.20), ("Professor", 0.15), ("Curriculum Designer", 0.30),
        ("Admin Staff", 0.55),
    ],
    "Marketing": [
        ("Marketing Manager", 0.30), ("Content Writer", 0.55),
        ("SEO Specialist", 0.50), ("Graphic Designer", 0.45),
    ],
    "Retail": [
        ("Cashier", 0.85), ("Store Manager", 0.30), ("Customer Support", 0.75),
        ("Merchandiser", 0.55),
    ],
    "Consulting": [
        ("Management Consultant", 0.20), ("Business Analyst", 0.40),
        ("Strategy Consultant", 0.20),
    ],
    "Logistics": [
        ("Truck Driver", 0.70), ("Supply Chain Analyst", 0.35),
        ("Warehouse Operator", 0.80), ("Logistics Manager", 0.30),
    ],
    "Energy": [
        ("Petroleum Engineer", 0.30), ("Solar Technician", 0.25),
        ("Energy Analyst", 0.35), ("Plant Operator", 0.55),
    ],
}

SKILLS_POOL = [
    "Python", "SQL", "Excel", "Machine Learning", "Prompt Engineering",
    "Cloud Computing", "Power BI", "Communication", "Leadership",
    "Data Visualization", "Project Management", "Deep Learning",
    "Negotiation", "Customer Service", "Statistics",
]

YEARS = list(range(2019, 2031))  # includes forecast years 2026-2030

# ---------------------------------------------------------------------------
# Row generation
# ---------------------------------------------------------------------------
records = []
row_id = 1

for country in COUNTRIES:
    country_ai_maturity = np.random.uniform(0.3, 0.95)  # baseline AI adoption strength
    for industry in INDUSTRIES:
        industry_ai_pressure = np.random.uniform(0.2, 0.9)
        roles = JOB_ROLES[industry]
        for role, base_risk in roles:
            for year in YEARS:
                year_factor = (year - 2019) / (2030 - 2019)  # 0 -> 1 over time

                # AI adoption grows over time, scaled by country + industry factors
                ai_adoption = np.clip(
                    country_ai_maturity * industry_ai_pressure * (0.4 + 0.6 * year_factor)
                    + np.random.normal(0, 0.05),
                    0.05, 0.99,
                )

                # Automation risk drifts slightly with AI adoption
                automation_risk = np.clip(
                    base_risk + 0.15 * (ai_adoption - 0.5) + np.random.normal(0, 0.03),
                    0.02, 0.98,
                )

                # Base salary (USD) - higher-risk / repetitive roles pay less
                base_salary = 95000 - (automation_risk * 55000)
                country_multiplier = {
                    "United States": 1.25, "Switzerland": 1.4, "Germany": 1.05,
                    "United Kingdom": 1.05, "Canada": 1.0, "Australia": 1.05,
                    "Japan": 0.95, "Singapore": 1.1, "Sweden": 1.0, "Netherlands": 1.05,
                    "South Korea": 0.85, "UAE": 1.1, "France": 0.95, "Italy": 0.8,
                    "Spain": 0.75, "China": 0.55, "India": 0.35, "Brazil": 0.45,
                    "Mexico": 0.4, "South Africa": 0.4, "Indonesia": 0.3,
                }.get(country, 0.8)
                salary = max(
                    8000,
                    base_salary * country_multiplier * (1 + 0.02 * year_factor * 5)
                    + np.random.normal(0, 3000),
                )

                # Employment change % (jobs gained/lost that year), tied to automation risk
                employment_change = np.random.normal(
                    loc=(0.5 - automation_risk) * 6, scale=2.0
                )

                # AI investment (arbitrary index, $M) scaled by adoption
                ai_investment = round(np.clip(ai_adoption * 500 + np.random.normal(0, 40), 5, None), 1)

                n_skills = np.random.randint(2, 5)
                top_skills = ", ".join(np.random.choice(SKILLS_POOL, size=n_skills, replace=False))

                records.append({
                    "record_id": row_id,
                    "year": year,
                    "country": country,
                    "industry": industry,
                    "job_role": role,
                    "ai_adoption_score": round(ai_adoption, 3),
                    "automation_risk": round(automation_risk, 3),
                    "avg_salary_usd": round(salary, 0),
                    "employment_change_pct": round(employment_change, 2),
                    "ai_investment_musd": ai_investment,
                    "top_skills": top_skills,
                })
                row_id += 1

df = pd.DataFrame(records)

# Introduce a small amount of realistic messiness for the cleaning notebook to fix
messy_idx = np.random.choice(df.index, size=int(len(df) * 0.01), replace=False)
df.loc[messy_idx, "avg_salary_usd"] = np.nan
dup_rows = df.sample(50, random_state=1)
df = pd.concat([df, dup_rows], ignore_index=True)

df.to_csv("/home/claude/AI-Global-Job-Market-Analysis/data/raw/ai_job_market_raw.csv", index=False)
print(f"Generated {len(df):,} rows -> data/raw/ai_job_market_raw.csv")
print(df.head())
