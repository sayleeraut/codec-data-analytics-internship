"""HR attrition dashboard.  Run: streamlit run app.py"""
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="HR attrition", layout="wide")


@st.cache_data
def load():
    return pd.read_csv(Path(__file__).parent / "outputs" / "employees_scored.csv")


df = load()
st.title("HR attrition dashboard")
st.caption("IBM sample data: the employees are fictional.")
dept = st.sidebar.multiselect("Department", sorted(df["Department"].unique()), default=sorted(df["Department"].unique()))
ot = st.sidebar.radio("Overtime", ["All", "Yes", "No"], horizontal=True)
view = df[df["Department"].isin(dept)]
if ot != "All":
    view = view[view["OverTime"] == ot]
if view.empty:
    st.info("No employees match these filters.")
    st.stop()
current = view[view["Left"] == 0]
overall = df["Left"].mean() * 100
a, b, c, d = st.columns(4)
a.metric("Employees", f"{len(view):,}")
b.metric("Attrition rate", f"{view['Left'].mean() * 100:.1f}%", f"{view['Left'].mean() * 100 - overall:+.1f} pts vs company", delta_color="inverse")
c.metric("Average monthly income", f"{view['MonthlyIncome'].mean():,.0f}")
d.metric("Current staff flagged", f"{int(current['High risk'].sum())}")
factor = st.selectbox("Compare attrition by", ["JobRole", "Department", "Age group", "Income group", "Tenure", "OverTime", "JobSatisfaction"])
g = view.groupby(factor)["Left"].agg(["mean", "size"])
left, right = st.columns([3, 2])
left.subheader(f"Attrition % by {factor}")
left.bar_chart((g["mean"] * 100).rename("Attrition %"), color="#2a78d6")
right.subheader("Numbers")
right.dataframe(pd.DataFrame({"Employees": g["size"], "Attrition %": (g["mean"] * 100).round(1)}), width="stretch")
st.subheader("Current employees for a supportive conversation")
st.dataframe(current[current["High risk"]].sort_values("Risk score", ascending=False)[["EmployeeNumber", "Department", "JobRole", "Tenure", "OverTime", "JobSatisfaction", "Risk score"]],
             hide_index=True, width="stretch", height=300)
st.warning("The score is often wrong. Use it to offer support, never for pay, promotion or dismissal decisions.")
