"""LOOPLOOM campaign dashboard — illustrative academic simulation.

Run with: streamlit run dashboard/dashboard.py
Install: pip install streamlit pandas plotly
"""
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "campaign_metrics.csv"

st.set_page_config(page_title="LOOPLOOM Campaign Dashboard", page_icon="♻️", layout="wide")
st.title("♻️ LOOPLOOM | Digital Campaign Command Center")
st.caption("Wear. Repeat. Reduce.  •  #WearItAgain  •  30-day academic campaign simulation")
st.warning("Illustrative planning data only — not live advertising or customer results.")

df = pd.read_csv(DATA)
total_reach = int(df.groupby("channel")["reach"].max().sum())
impressions = int(df["impressions"].sum())
clicks = int(df["clicks"].sum())
visits = int(df["website_visits"].sum())
carts = int(df["add_to_cart"].sum())
purchases = int(df["purchases"].sum())
spend = int(df["spend_inr"].sum())
ctr = clicks / impressions * 100 if impressions else 0
engagement = df["engagement_rate"].mean()

cols = st.columns(6)
for col, label, value in zip(
    cols,
    ["Reach (sum of channel peaks)", "Impressions", "Avg. engagement", "CTR", "Website visits", "Add-to-carts"],
    [f"{total_reach:,}", f"{impressions:,}", f"{engagement:.1f}%", f"{ctr:.2f}%", f"{visits:,}", f"{carts:,}"],
):
    col.metric(label, value)

left, right = st.columns(2)
with left:
    weekly = df.groupby("week", as_index=False)[["impressions", "clicks"]].sum()
    fig = px.line(weekly, x="week", y=["impressions", "clicks"], markers=True,
                  title="Weekly campaign activity", labels={"value": "Count", "variable": "Metric"})
    st.plotly_chart(fig, use_container_width=True)
with right:
    channel = df.groupby("channel", as_index=False)[["spend_inr", "clicks", "purchases"]].sum()
    fig = px.bar(channel, x="channel", y="spend_inr", color="channel", title="Illustrative spend by channel")
    st.plotly_chart(fig, use_container_width=True)

funnel = pd.DataFrame({"Stage": ["Website visits", "Add-to-carts", "Purchases"],
                       "Count": [visits, carts, purchases]})
st.plotly_chart(px.funnel(funnel, x="Count", y="Stage", title="Campaign conversion funnel"),
                use_container_width=True)
st.subheader("Channel breakdown")
st.dataframe(channel, use_container_width=True, hide_index=True)
st.caption(f"Illustrative spend: ₹{spend:,}  |  Purchases: {purchases:,}. Metrics are synthetic examples for learning.")
