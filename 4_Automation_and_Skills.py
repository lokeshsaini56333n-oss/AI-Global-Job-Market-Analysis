import pandas as pd
import streamlit as st
import plotly.express as px
from collections import Counter
import os

st.set_page_config(page_title="Automation & Skills", page_icon="🤖", layout="wide")
st.title("🤖 Automation Risk & Skills in Demand")

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data", "processed", "ai_job_market_clean.csv")


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


df = st.session_state.get("filtered_df")
if df is None:
    df = load_data()

st.subheader("Jobs by Risk Band")
band_counts = df["risk_band"].value_counts().reset_index()
band_counts.columns = ["risk_band", "count"]
fig = px.pie(band_counts, names="risk_band", values="count", hole=0.4,
             color="risk_band",
             color_discrete_map={"Low Risk": "#2ecc71", "Medium Risk": "#f1c40f", "High Risk": "#e74c3c"})
st.plotly_chart(fig, use_container_width=True)

c1, c2 = st.columns(2)
with c1:
    st.subheader("Highest Risk Roles")
    top_risk = df.groupby("job_role")["automation_risk"].mean().sort_values(ascending=False).head(10).reset_index()
    fig = px.bar(top_risk, x="automation_risk", y="job_role", orientation="h")
    fig.update_xaxes(tickformat=".0%")
    st.plotly_chart(fig, use_container_width=True)
with c2:
    st.subheader("Safest Roles")
    safe = df.groupby("job_role")["automation_risk"].mean().sort_values().head(10).reset_index()
    fig = px.bar(safe, x="automation_risk", y="job_role", orientation="h", color_discrete_sequence=["#2ecc71"])
    fig.update_xaxes(tickformat=".0%")
    st.plotly_chart(fig, use_container_width=True)

st.divider()
st.subheader("Top Skills in Demand")
skill_series = df["top_skills"].dropna().str.split(", ").explode()
skill_counts = skill_series.value_counts().reset_index()
skill_counts.columns = ["skill", "count"]
fig = px.bar(skill_counts.head(15), x="count", y="skill", orientation="h", title="Skill Frequency (Top 15)")
st.plotly_chart(fig, use_container_width=True)

st.subheader("Employment Change: Jobs Gained vs Lost (approx, by industry)")
emp = df.groupby("industry")["employment_change_pct"].mean().sort_values().reset_index()
fig = px.bar(emp, x="employment_change_pct", y="industry", orientation="h",
             color="employment_change_pct", color_continuous_scale="RdYlGn",
             title="Average Employment Change % by Industry")
st.plotly_chart(fig, use_container_width=True)
