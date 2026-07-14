# AI Impact on the Global Job Market

An end-to-end data analytics & business intelligence project analyzing how AI adoption
affects employment, salaries, job demand, and in-demand skills across 20 countries and
10 industries — built with Python, Streamlit, and Excel.

> **Dataset note:** This project ships with a **synthetic but realistic** dataset
> (`data/generate_data.py`) so the project runs end-to-end out of the box. The generation
> logic encodes plausible relationships (e.g. higher automation-risk roles → lower salaries,
> AI adoption rising over time) rather than being random noise. Swap in a real dataset
> (World Economic Forum Future of Jobs, OECD, Kaggle, World Bank, ILO) by matching the
> column names in `data/processed/ai_job_market_clean.csv` — everything downstream
> (notebooks, dashboard, Excel workbook) will keep working unchanged.

## Live components

| Component | What it is | Where |
|---|---|---|
| **Streamlit dashboard** | 6-page interactive BI app (Home, Global Map, Industry, Salary, Automation & Skills, Forecast) | `dashboard/` |
| **Excel workbook** | 8-sheet workbook with live SUMIFS/AVERAGEIFS/COUNTIFS/INDEX-MATCH formulas + 10 charts | `excel_dashboard/AI_Job_Analysis.xlsx` |
| **Notebooks** | Cleaning → EDA → Trend Analysis → ML Predictions, fully executed with saved outputs | `notebooks/` |
| **Data pipeline** | Synthetic data generator + cleaning script | `data/` |

## Project structure

```
AI-Global-Job-Market-Analysis/
│
├── data/
│   ├── generate_data.py          # builds the synthetic raw dataset
│   ├── clean_data.py             # cleans it (standalone script mirroring notebook 01)
│   ├── raw/ai_job_market_raw.csv
│   └── processed/
│       ├── ai_job_market_clean.csv
│       └── ai_adoption_forecast.csv   # produced by notebook 04
│
├── notebooks/
│   ├── 01_Data_Cleaning.ipynb
│   ├── 02_EDA.ipynb
│   ├── 03_Trend_Analysis.ipynb
│   └── 04_Predictions.ipynb
│
├── dashboard/
│   ├── Home.py                   # executive summary + global filters
│   └── pages/
│       ├── 1_Global_Map.py
│       ├── 2_Industry_Analysis.py
│       ├── 3_Salary_Analysis.py
│       ├── 4_Automation_and_Skills.py
│       └── 5_Forecast.py         # includes the "predict for a country/industry/role" tool
│
├── excel_dashboard/
│   └── AI_Job_Analysis.xlsx
│
├── reports/                      # drop a generated PDF/summary report here
├── assets/                       # chart PNGs exported from the notebooks
├── app.py                        # note on how to launch the dashboard
├── requirements.txt
├── LICENSE
└── README.md
```

## Setup

```bash
git clone <your-repo-url>
cd AI-Global-Job-Market-Analysis
python -m venv venv && source venv/bin/activate   # optional but recommended
pip install -r requirements.txt
```

## Rebuild the data (optional — the repo already ships with generated data)

```bash
python data/generate_data.py
python data/clean_data.py
# or run notebooks/01_Data_Cleaning.ipynb through 04_Predictions.ipynb in order,
# which also regenerates data/processed/ai_adoption_forecast.csv
```

## Run the dashboard

Streamlit's page sidebar is auto-discovered from a `pages/` folder that's a
**sibling of the entry script**, so launch it from `dashboard/`:

```bash
streamlit run dashboard/Home.py
```

Then open the local URL Streamlit prints (defaults to `http://localhost:8501`).

## Explore the Excel workbook

Open `excel_dashboard/AI_Job_Analysis.xlsx`. Every number is a live formula
(SUMIFS / AVERAGEIFS / COUNTIFS / RANK / LARGE / INDEX-MATCH) referencing the
`Data` sheet — edit a row on `Data` and every summary sheet and chart recalculates.
See the `README` tab inside the workbook for a sheet-by-sheet guide.

## Key findings (from the shipped synthetic dataset)

- Retail and Manufacturing carry the highest average automation risk; Healthcare and
  Education the lowest.
- AI adoption has risen steadily across all industries since 2019, with Information
  Technology and Finance leading.
- Roles with higher automation risk correlate with lower average salaries.
- Python, SQL, and Prompt Engineering are among the most frequently listed in-demand skills.
- The forecast (linear trend extrapolation) projects continued AI adoption growth
  through 2030 across every industry, with IT and Finance projected to lead.

## Future improvements

- Replace the synthetic dataset with a real one (WEF Future of Jobs, OECD, ILO, World Bank).
- Deploy the Streamlit app (e.g. Streamlit Community Cloud) and link the live demo here.
- Add authentication/usage tracking if this becomes a shared internal tool.
- Expand the ML model beyond automation-risk regression to a multi-output forecast.

## License

MIT — see [LICENSE](LICENSE).
