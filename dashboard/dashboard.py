import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "campaign_metrics.csv")
spend = df["spend_inr"].sum()
clicks = df["clicks"].sum()
impressions = df["impressions"].sum()
conversions = df["conversions"].sum()
revenue = df["revenue_inr"].sum()

print(f"Impressions: {impressions:,}")
print(f"Clicks: {clicks:,}")
print(f"CTR: {clicks / impressions * 100:.2f}%")
print(f"CPC: ₹{spend / clicks:.2f}")
print(f"CPA: ₹{spend / conversions:.2f}")
print(f"ROAS: {revenue / spend:.2f}x")

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(df["day"], df["impressions"], label="Impressions")
ax.set_title("EcoSip — Daily Campaign Impressions (Simulated)")
ax.set_xlabel("Campaign day")
ax.set_ylabel("Impressions")
ax.grid(alpha=0.25)
ax.legend()
fig.tight_layout()
fig.savefig(ROOT / "assets" / "ecosip_dashboard.png", dpi=160)
