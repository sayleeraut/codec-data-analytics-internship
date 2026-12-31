"""Live-style sentiment dashboard. Replays historical tweets in time order.  Run: streamlit run app.py"""
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Airline sentiment", layout="wide")
COLORS = {"negative": "#eb6834", "neutral": "#8a8984", "positive": "#1baf7a"}


@st.cache_data
def load():
    return pd.read_csv(Path(__file__).parent / "outputs" / "tweets_scored.csv", parse_dates=["time"])


df = load()
st.title("Airline sentiment monitor")
st.caption("Replay of real tweets from 16-24 February 2015 (not a live feed). Sentiment is predicted by the TF-IDF model.")
with st.sidebar:
    airlines = st.multiselect("Airlines", sorted(df["airline"].unique()), default=sorted(df["airline"].unique()))
    keyword = st.text_input("Keyword or hashtag", placeholder="e.g. delayed").lstrip("#")
    step = st.slider("Tweets added every 2 seconds", 10, 200, 50, 10)
    alert = st.slider("Alert when negative share exceeds (%)", 40, 95, 75)
    playing = st.toggle("Play", value=False)
    restart = st.button("Restart")

view = df[df["airline"].isin(airlines)]
if keyword:
    view = view[view["text"].str.contains(keyword, case=False, regex=False)]
if view.empty:
    st.info("No tweets match these filters.")
    st.stop()
if restart or "pos" not in st.session_state:
    st.session_state.pos = 1000


@st.fragment(run_every=2 if playing else None)
def board():
    if playing:
        st.session_state.pos = min(st.session_state.pos + step, len(view))
    seen = view.iloc[: max(1, min(st.session_state.pos, len(view)))]
    recent = seen.tail(200)
    neg = (recent["predicted"] == "negative").mean() * 100
    a, b, c, d = st.columns(4)
    a.metric("Replay time", seen["time"].iloc[-1].strftime("%d %b %H:%M"))
    b.metric("Tweets so far", f"{len(seen):,}")
    c.metric("Negative (last 200)", f"{neg:.0f}%")
    d.metric("Positive (last 200)", f"{(recent['predicted'] == 'positive').mean() * 100:.0f}%")
    (st.error if neg > alert else st.success)(f"{'Alert: negative' if neg > alert else 'Normal: negative'} share is {neg:.0f}% (limit {alert}%)")
    left, right = st.columns(2)
    left.subheader("Tweets per hour")
    hourly = seen.groupby([pd.Grouper(key="time", freq="h"), "predicted"]).size().unstack(fill_value=0)
    left.area_chart(hourly, color=[COLORS[k] for k in hourly.columns], stack=True)
    right.subheader("Sentiment by airline (%)")
    share = pd.crosstab(seen["airline"], seen["predicted"], normalize="index") * 100
    right.bar_chart(share, color=[COLORS[k] for k in share.columns], horizontal=True)
    st.subheader("Latest tweets")
    st.dataframe(seen.tail(10)[::-1][["time", "airline", "predicted", "text"]], hide_index=True, width="stretch")


board()
