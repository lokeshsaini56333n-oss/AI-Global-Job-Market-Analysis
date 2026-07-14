import pandas as pd
import streamlit as st
import plotly.express as px
import os

st.set_page_config(page_title="Salary Analysis", page_icon="💰", layout="wide")
st.title("💰 Salary Analysis")

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data", "processed", "ai_job_market_clean.csv")


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


df = st.session_state.get("filtered_df")
if df is None:
    df = load_data()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Average Salary", f"${df['avg_salary_usd'].mean():,.0f}")
col2.metric("Median Salary", f"${df['avg_salary_usd'].median():,.0f}")
first_year, last_year = df["year"].min(), df["year"].max()
growth = (
    df[df.year == last_year]["avg_salary_usd"].mean()
    / max(df[df.year == first_year]["avg_salary_usd"].mean(), 1) - 1
) if first_year != last_year else 0
col3.metric("Growth (range start→end)", f"{growth:.1%}")
top_paying_role = df.groupby("job_role")["avg_salary_usd"].mean().idxmax()
col4.metric("Highest Paying Role", top_paying_role)

c1, c2 = st.columns(2)
with c1:
    fig = px.histogram(df, x="avg_salary_usd", nbins=40, title="Salary Distribution (Histogram)")
    st.plotly_chart(fig, use_container_width=True)
with c2:
    fig = px.box(df, x="industry", y="avg_salary_usd", title="Salary Spread by Industry (Box Plot)")
    fig.update_xaxes(tickangle=30)
    st.plotly_chart(fig, use_container_width=True)

fig = px.violin(df, x="risk_band", y="avg_salary_usd", box=True, points=False,
                 title="Salary Density by Automation Risk Band (Violin Plot)")
st.plotly_chart(fig, use_container_width=True)

st.subheader("Salary Trend Over Time")
trend = df.groupby("year", as_index=False)["avg_salary_usd"].mean()
fig = px.line(trend, x="year", y="avg_salary_usd", markers=True)
st.plotly_chart(fig, use_container_width=True)

st.subheader("Top / Bottom Paying Roles")
role_salary = df.groupby("job_role")["avg_salary_usd"].mean().sort_values(ascending=False)
c3, c4 = st.columns(2)
c3.write("**Top 10**")
c3.dataframe(role_salary.head(10).round(0))
c4.write("**Bottom 10**")
c4.dataframe(role_salary.tail(10).round(0))
