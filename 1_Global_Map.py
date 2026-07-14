import pandas as pd
import streamlit as st
import plotly.express as px
import os

st.set_page_config(page_title="Global Map", page_icon="🗺️", layout="wide")
st.title("🗺️ Global AI Impact Map")

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data", "processed", "ai_job_market_clean.csv")


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


df = st.session_state.get("filtered_df")
if df is None:
    df = load_data()

metric = st.selectbox(
    "Map metric",
    ["ai_adoption_score", "automation_risk", "avg_salary_usd", "employment_change_pct"],
    format_func=lambda x: {
        "ai_adoption_score": "AI Adoption Score",
        "automation_risk": "Automation Risk",
        "avg_salary_usd": "Average Salary (USD)",
        "employment_change_pct": "Employment Change (%)",
    }[x],
)

country_agg = df.groupby("country", as_index=False)[metric].mean()

fig = px.choropleth(
    country_agg,
    locations="country",
    locationmode="country names",
    color=metric,
    color_continuous_scale="Viridis" if metric != "employment_change_pct" else "RdYlGn",
    title=f"{metric.replace('_', ' ').title()} by Country",
)
fig.update_layout(height=550, margin=dict(l=0, r=0, t=40, b=0))
st.plotly_chart(fig, use_container_width=True)

st.subheader("Country Ranking")
st.dataframe(
    country_agg.sort_values(metric, ascending=False).reset_index(drop=True),
    use_container_width=True,
)
