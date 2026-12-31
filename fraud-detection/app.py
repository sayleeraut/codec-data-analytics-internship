"""Fraud alert dashboard for the test period.  Run: streamlit run app.py"""
import json
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Fraud alerts", layout="wide")
OUT = Path(__file__).parent / "outputs"


@st.cache_data
def load():
    return pd.read_csv(OUT / "scored_transactions.csv"), json.loads((OUT / "settings.json").read_text())


df, settings = load()
st.title("Fraud alert dashboard")
st.caption(f"Card transactions from the notebook's test period, scored by: {settings['model']}. The data is historical and anonymised.")
default = float(settings["threshold"])
top = float(df["risk_score"].max())
limit = st.sidebar.slider("Alert threshold (lower = more alerts)", 0.0, round(top, 2), min(round(default, 2), round(top, 2)), 0.01)
st.sidebar.write(f"Threshold chosen in the notebook: **{default:.2f}**")
alerts = df[df["risk_score"] >= limit].sort_values("risk_score", ascending=False)
caught, total = int(alerts["actual_fraud"].sum()), int(df["actual_fraud"].sum())
a, b, c, d = st.columns(4)
a.metric("Transactions", f"{len(df):,}")
b.metric("Alerts", f"{len(alerts):,}")
c.metric("Frauds caught", f"{caught} of {total}")
d.metric("Alerts that are real fraud", f"{caught / len(alerts):.0%}" if len(alerts) else "-")
missed = df[(df["actual_fraud"] == 1) & (df["risk_score"] < limit)]
if len(missed):
    st.warning(f"{len(missed)} frauds worth {missed['Amount'].sum():,.0f} are missed at this threshold.")
left, right = st.columns([1, 1])
left.subheader("Alerts per hour")
left.bar_chart((alerts["Time"] // 3600).astype(int).value_counts().sort_index().rename("Alerts"), color="#eb6834")
right.subheader("Alert queue (highest risk first)")
right.dataframe(alerts.assign(Result=alerts["actual_fraud"].map({1: "Fraud", 0: "False alarm"}))[["Time", "Amount", "risk_score", "Result"]],
                hide_index=True, width="stretch", height=360)
st.caption("'Result' is only known because this is labelled historical data. A live system would not show it.")
