import pandas as pd
import streamlit as st
import plotly.express as px
import os

st.set_page_config(page_title="Forecast", page_icon="📈", layout="wide")
st.title("📈 Forecast: AI Adoption to 2030")

BASE = os.path.join(os.path.dirname(__file__), "..", "..")
CLEAN_PATH = os.path.join(BASE, "data", "processed", "ai_job_market_clean.csv")
FORECAST_PATH = os.path.join(BASE, "data", "processed", "ai_adoption_forecast.csv")


@st.cache_data
def load_data():
    df = pd.read_csv(CLEAN_PATH)
    forecast = pd.read_csv(FORECAST_PATH)
    return df, forecast


df, forecast = load_data()

st.markdown("Forecast is generated in `notebooks/04_Predictions.ipynb` using a linear trend fit per industry, "
            "extrapolated from 2019-2025 actuals to 2026-2030.")

fig = px.line(forecast, x="year", y="predicted_ai_adoption", color="industry",
              title="Forecasted AI Adoption by Industry (2026-2030)", markers=True)
fig.update_yaxes(tickformat=".0%")
st.plotly_chart(fig, use_container_width=True)

st.divider()
st.subheader("🔮 Try it: predict for a Country / Industry / Job Role")
st.caption("Bonus feature — combines historical averages with the industry-level forecast trend to give a rough "
           "outlook. This is a simplified illustrative estimate, not a certified projection.")

c1, c2, c3 = st.columns(3)
country = c1.selectbox("Country", sorted(df["country"].unique()))
industry = c2.selectbox("Industry", sorted(df["industry"].unique()))
roles_for_industry = sorted(df[df["industry"] == industry]["job_role"].unique())
role = c3.selectbox("Job Role", roles_for_industry)

subset = df[(df.country == country) & (df.industry == industry) & (df.job_role == role)]
industry_forecast_2030 = forecast[(forecast.industry == industry) & (forecast.year == 2030)]["predicted_ai_adoption"]

if len(subset):
    current_risk = subset["automation_risk"].mean()
    current_salary = subset["avg_salary_usd"].mean()
    current_adoption = subset["ai_adoption_score"].mean()
    projected_2030_adoption = float(industry_forecast_2030.iloc[0]) if len(industry_forecast_2030) else current_adoption
    projected_risk_2030 = min(1.0, current_risk + 0.15 * (projected_2030_adoption - current_adoption))
    top_skills = df[df.job_role == role]["top_skills"].dropna().str.split(", ").explode().value_counts().head(5)

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Current Automation Risk", f"{current_risk:.0%}")
    m2.metric("Projected Risk (2030)", f"{projected_risk_2030:.0%}", delta=f"{(projected_risk_2030-current_risk):+.0%}")
    m3.metric("Current Avg Salary", f"${current_salary:,.0f}")
    m4.metric("Projected AI Adoption (2030)", f"{projected_2030_adoption:.0%}")

    st.write("**Recommended skills to strengthen (most in-demand for this role):**")
    st.dataframe(top_skills.rename("mentions"))
else:
    st.warning("No historical data for that exact combination — try a different Country/Industry/Role.")

st.divider()
st.subheader("Industry Growth Outlook 2030 vs 2025")
comp = forecast[forecast.year == 2030].merge(
    df[df.year == 2025].groupby("industry")["ai_adoption_score"].mean().reset_index().rename(
        columns={"ai_adoption_score": "adoption_2025"}
    ),
    on="industry",
)
comp["change"] = comp["predicted_ai_adoption"] - comp["adoption_2025"]
fig = px.bar(comp.sort_values("change", ascending=False), x="industry", y="change",
             title="Projected Change in AI Adoption, 2025 → 2030", color="change", color_continuous_scale="Blues")
fig.update_yaxes(tickformat=".0%")
st.plotly_chart(fig, use_container_width=True)
