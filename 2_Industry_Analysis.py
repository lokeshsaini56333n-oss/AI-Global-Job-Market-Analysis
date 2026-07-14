import pandas as pd
import streamlit as st
import plotly.express as px
import os

st.set_page_config(page_title="Industry Analysis", page_icon="🏭", layout="wide")
st.title("🏭 Industry Analysis")

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data", "processed", "ai_job_market_clean.csv")


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


df = st.session_state.get("filtered_df")
if df is None:
    df = load_data()

industry_agg = df.groupby("industry", as_index=False).agg(
    avg_ai_adoption=("ai_adoption_score", "mean"),
    avg_automation_risk=("automation_risk", "mean"),
    avg_salary=("avg_salary_usd", "mean"),
    avg_employment_change=("employment_change_pct", "mean"),
    avg_ai_investment=("ai_investment_musd", "mean"),
)

c1, c2 = st.columns(2)
with c1:
    fig = px.bar(
        industry_agg.sort_values("avg_ai_adoption", ascending=False),
        x="industry", y="avg_ai_adoption", title="Average AI Adoption by Industry",
    )
    fig.update_yaxes(tickformat=".0%")
    st.plotly_chart(fig, use_container_width=True)
with c2:
    fig = px.bar(
        industry_agg.sort_values("avg_employment_change", ascending=False),
        x="industry", y="avg_employment_change", title="Average Employment Change (%) by Industry",
        color="avg_employment_change", color_continuous_scale="RdYlGn",
    )
    st.plotly_chart(fig, use_container_width=True)

c3, c4 = st.columns(2)
with c3:
    fig = px.bar(
        industry_agg.sort_values("avg_salary", ascending=False),
        x="industry", y="avg_salary", title="Average Salary (USD) by Industry",
    )
    st.plotly_chart(fig, use_container_width=True)
with c4:
    fig = px.bar(
        industry_agg.sort_values("avg_ai_investment", ascending=False),
        x="industry", y="avg_ai_investment", title="Average AI Investment ($M) by Industry",
    )
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Industry Detail Table")
st.dataframe(industry_agg.round(3), use_container_width=True)

st.subheader("Drill down: Job Roles within an Industry")
selected_industry = st.selectbox("Choose an industry", sorted(df["industry"].unique()))
role_df = df[df["industry"] == selected_industry].groupby("job_role", as_index=False).agg(
    avg_automation_risk=("automation_risk", "mean"),
    avg_salary=("avg_salary_usd", "mean"),
)
fig = px.scatter(
    role_df, x="avg_salary", y="avg_automation_risk", text="job_role",
    title=f"Risk vs Salary — {selected_industry}",
)
fig.update_traces(textposition="top center")
st.plotly_chart(fig, use_container_width=True)
