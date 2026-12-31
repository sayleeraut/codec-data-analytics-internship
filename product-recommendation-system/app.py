"""Product recommendation web app.  Run: streamlit run app.py"""
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Product recommendations", layout="wide")
OUT = Path(__file__).parent / "outputs"


@st.cache_data
def load():
    return [pd.read_csv(OUT / f"{n}.csv") for n in ("customer_recommendations", "similar_products", "customer_history")]


recs, similar, history = load()
st.title("Product recommendations")
st.caption("UK online gift shop, 2010-2011 (UCI Online Retail).")
by_customer, by_product = st.tabs(["For a customer", "Similar products"])
with by_customer:
    ids = sorted(recs["CustomerID"].unique())
    who = st.selectbox("Customer number", ids, index=ids.index(17850) if 17850 in ids else 0)
    left, right = st.columns(2)
    left.subheader("Bought most often")
    left.dataframe(history[history["CustomerID"] == who][["Product", "orders"]].rename(columns={"orders": "Orders"}), hide_index=True, width="stretch")
    right.subheader("Suggested next")
    right.dataframe(recs[recs["CustomerID"] == who][["rank", "Product"]].rename(columns={"rank": "Rank"}), hide_index=True, width="stretch")
with by_product:
    labels = similar.drop_duplicates("StockCode").assign(label=lambda d: d["Product"] + "  [" + d["StockCode"].astype(str) + "]").set_index("label")["StockCode"].sort_index()
    pick = st.selectbox("Product (type to search)", labels.index)
    st.subheader("Customers who bought this also bought")
    st.dataframe(similar[(similar["StockCode"] == labels[pick]) & (similar["score"] > 0)][["rank", "Similar product", "score"]].rename(columns={"rank": "Rank", "score": "Similarity"}),
                 hide_index=True, width="stretch")
