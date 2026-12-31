"""Social media engagement dashboard.  Run: streamlit run app.py"""
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Facebook engagement", layout="wide")


@st.cache_data
def load():
    return pd.read_csv(Path(__file__).parent / "outputs" / "posts_clean.csv")


df = load()
st.title("Social media engagement dashboard")
st.caption("Facebook posts of a cosmetics brand, 2014 (UCI Facebook Metrics). The source does not name the weekdays or the time zone.")
types = st.sidebar.multiselect("Post type", sorted(df["type"].unique()), default=sorted(df["type"].unique()))
paid = st.sidebar.radio("Promotion", ["All", "Organic", "Paid"], horizontal=True)
months = st.sidebar.slider("Months of 2014", 1, 12, (1, 12))
view = df[df["type"].isin(types) & df["month"].between(*months)]
if paid != "All":
    view = view[view["paid"] == paid]
if view.empty:
    st.info("No posts match these filters.")
    st.stop()
cols = st.columns(6)
for col, (k, v) in zip(cols, {"Posts": len(view), "Likes": view["like"].sum(), "Comments": view["comment"].sum(), "Shares": view["share"].sum(),
                              "Median reach": view["reach"].median()}.items()):
    col.metric(k, f"{v:,.0f}")
cols[5].metric("Median engagement", f"{view['engagement_rate'].median():.1f}%")
names = {"Interactions (likes + comments + shares)": "interactions", "Engagement rate (%)": "engagement_rate", "Reach": "reach", "Impressions": "impressions"}
m = names[st.selectbox("Measure (median per post)", list(names))]
tabs = st.columns(2)
for i, (title, key) in enumerate([("By post type", "type"), ("By content category", "category"), ("By hour", "hour"), ("By day (1-7)", "day")]):
    with tabs[i % 2]:
        st.subheader(title)
        st.bar_chart(view.groupby(key)[m].median(), color="#2a78d6")
        small = view[key].value_counts()
        small = small[small < 20]
        if len(small):
            st.caption("Fewer than 20 posts, so be careful: " + ", ".join(f"{k} ({n})" for k, n in small.sort_index().items()))
st.subheader("Top posts")
st.dataframe(view.nlargest(10, m)[["type", "category", "month", "day", "hour", "paid", "reach", "like", "comment", "share", "engagement_rate"]].round(1), hide_index=True, width="stretch")
