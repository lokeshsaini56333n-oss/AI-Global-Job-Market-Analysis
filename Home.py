import pandas as pd
import streamlit as st
import plotly.express as px
import os

st.set_page_config(
    page_title="AI Impact on the Global Job Market",
    page_icon="🌐",
    layout="wide",
)

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "processed", "ai_job_market_clean.csv")


@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    return df


df = load_data()

st.title("🌐 AI Impact on the Global Job Market")
st.caption("An end-to-end data analytics & business intelligence project · synthetic dataset, 20 countries, 10 industries, 2019-2025")

st.markdown(
    "Use the sidebar to navigate between the **Global Map**, **Industry Analysis**, "
    "**Salary Analysis**, **Automation & Skills**, and **Forecast** pages. "
    "This home page gives the executive summary."
)

# ---------------------------------------------------------------------------
# Sidebar filters (shared context, stored in session_state for other pages)
# ---------------------------------------------------------------------------
st.sidebar.header("Global Filters")
years = st.sidebar.slider(
    "Year range", int(df["year"].min()), int(df["year"].max()),
    (int(df["year"].min()), 2025),
)
countries = st.sidebar.multiselect("Countries", sorted(df["country"].unique()), default=[])
industries = st.sidebar.multiselect("Industries", sorted(df["industry"].unique()), default=[])

filtered = df[(df["year"] >= years[0]) & (df["year"] <= years[1])]
if countries:
    filtered = filtered[filtered["country"].isin(countries)]
if industries:
    filtered = filtered[filtered["industry"].isin(industries)]

st.session_state["filtered_df"] = filtered
st.session_state["full_df"] = df

# ---------------------------------------------------------------------------
# Executive KPIs
# ---------------------------------------------------------------------------
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Countries", filtered["country"].nunique())
col2.metric("Job Roles", filtered["job_role"].nunique())
col3.metric("Avg AI Adoption", f"{filtered['ai_adoption_score'].mean():.0%}")
col4.metric("Avg Salary", f"${filtered['avg_salary_usd'].mean():,.0f}")
highest_risk_industry = (
    filtered.groupby("industry")["automation_risk"].mean().idxmax()
    if len(filtered) else "N/A"
)
col5.metric("Highest-Risk Industry", highest_risk_industry)

st.divider()

c1, c2 = st.columns(2)

with c1:
    st.subheader("AI Adoption Over Time")
    trend = filtered.groupby("year")["ai_adoption_score"].mean().reset_index()
    fig = px.line(trend, x="year", y="ai_adoption_score", markers=True)
    fig.update_yaxes(tickformat=".0%", title="Avg AI Adoption")
    st.plotly_chart(fig, use_container_width=True)

with c2:
    st.subheader("Automation Risk by Industry")
    risk = filtered.groupby("industry")["automation_risk"].mean().sort_values().reset_index()
    fig = px.bar(risk, x="automation_risk", y="industry", orientation="h")
    fig.update_xaxes(tickformat=".0%", title="Avg Automation Risk")
    st.plotly_chart(fig, use_container_width=True)

st.subheader("AI-Generated Insights")
insights = []
if len(filtered):
    top_industry = filtered.groupby("industry")["ai_adoption_score"].mean().idxmax()
    fastest_growing = (
        filtered[filtered["year"].isin([years[1] - 1, years[1]])]
        .groupby("industry")["employment_change_pct"].mean().idxmax()
    )
    top_skill_series = filtered["top_skills"].dropna().str.split(", ").explode()
    top_skill = top_skill_series.value_counts().idxmax() if len(top_skill_series) else "N/A"

    insights = [
        f"**{top_industry}** shows the highest average AI adoption in the selected range.",
        f"**{fastest_growing}** shows the strongest employment growth in the most recent year.",
        f"**{top_skill}** is the most frequently listed in-demand skill across selected filters.",
        f"**{highest_risk_industry}** carries the highest average automation risk.",
    ]
for i in insights:
    st.markdown(f"- {i}")

st.info("Navigate using the sidebar (Pages) to explore Global Map, Industry, Salary, Automation & Skills, and Forecast views.")
