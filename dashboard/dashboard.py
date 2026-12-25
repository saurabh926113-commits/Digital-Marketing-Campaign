"""EcoSip campaign dashboard — illustrative academic simulation.

Run: streamlit run dashboard/dashboard.py
Install: pip install streamlit pandas plotly
"""
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "campaign_metrics.csv")

st.set_page_config(page_title="EcoSip Campaign Dashboard", page_icon="💧", layout="wide")
st.title("💧 EcoSip | Digital Campaign Dashboard")
st.caption("Sip Smart. Live Green. | Refill Your Day | 30-day campaign simulation")
st.warning("Academic simulation: all figures are illustrative, not live advertising results.")

impressions = int(df["impressions"].sum())
clicks = int(df["clicks"].sum())
visits = int(df["website_visits"].sum())
conversions = int(df["conversions"].sum())
spend = int(df["spend_inr"].sum())
ctr = clicks / impressions * 100 if impressions else 0
engagement = df["engagement_rate"].mean()

cols = st.columns(5)
for col, label, value in zip(cols,
    ["Impressions", "Clicks", "Avg. engagement", "CTR", "Website visits"],
    [f"{impressions:,}", f"{clicks:,}", f"{engagement:.1f}%", f"{ctr:.2f}%", f"{visits:,}"]):
    col.metric(label, value)

left, right = st.columns(2)
with left:
    weekly = df.groupby("week", as_index=False)[["impressions", "clicks"]].sum()
    st.plotly_chart(px.line(weekly, x="week", y=["impressions", "clicks"],
        markers=True, title="Weekly campaign performance"), use_container_width=True)
with right:
    channel = df.groupby("channel", as_index=False)[["spend_inr", "clicks", "conversions"]].sum()
    st.plotly_chart(px.pie(channel, names="channel", values="spend_inr",
        title="Illustrative budget by channel"), use_container_width=True)

funnel = pd.DataFrame({"Stage": ["Website visits", "Conversions"],
                       "Count": [visits, conversions]})
st.plotly_chart(px.funnel(funnel, x="Count", y="Stage",
    title="Campaign conversion funnel"), use_container_width=True)
st.subheader("Channel performance")
st.dataframe(channel, use_container_width=True, hide_index=True)
st.caption(f"Illustrative spend: ₹{spend:,} | Conversions: {conversions:,}. Synthetic data for learning only.")
