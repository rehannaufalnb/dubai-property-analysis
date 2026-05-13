"""
Dubai Property Market Analysis (2020–2024)
Author: Rehan Naufal Nalakath
Tools: Python, pandas, NumPy, matplotlib, seaborn
"""

# ── 1. IMPORTS ────────────────────────────────────────────────────────────────
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os

# ── 2. SETTINGS ───────────────────────────────────────────────────────────────
sns.set_theme(style="whitegrid", palette="Blues_d")
plt.rcParams["figure.dpi"] = 130
plt.rcParams["font.family"] = "DejaVu Sans"
OUTPUT_DIR = "charts"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ── 3. LOAD & INSPECT DATA ────────────────────────────────────────────────────
df = pd.read_csv("dubai_properties.csv")

print("=" * 55)
print("  DUBAI PROPERTY MARKET ANALYSIS  |  2020–2024")
print("=" * 55)
print(f"\nDataset shape : {df.shape[0]:,} rows × {df.shape[1]} columns")
print(f"Years covered : {df['year'].min()} – {df['year'].max()}")
print(f"Areas         : {df['area'].nunique()}")
print(f"Property types: {df['property_type'].unique().tolist()}")
print(f"\nMissing values:\n{df.isnull().sum()}")

# ── 4. CLEAN DATA ─────────────────────────────────────────────────────────────
# Remove obvious outliers: prices below AED 100k or above 100M
before = len(df)
df = df[(df["total_price_aed"] >= 100_000) & (df["total_price_aed"] <= 100_000_000)]
print(f"\nOutliers removed: {before - len(df)} rows")
print(f"Clean dataset   : {len(df):,} rows")

# ── 5. FEATURE ENGINEERING ────────────────────────────────────────────────────
# Annual estimated rental income from yield %
df["annual_rent_aed"] = (df["total_price_aed"] * df["rental_yield_pct"]) / 100
# Price bucket
df["price_bucket"] = pd.cut(
    df["total_price_aed"],
    bins=[0, 500_000, 1_000_000, 2_000_000, 5_000_000, 100_000_000],
    labels=["<500K", "500K–1M", "1M–2M", "2M–5M", "5M+"]
)

# ── 6. SUMMARY STATISTICS ─────────────────────────────────────────────────────
print("\n── Summary Statistics ─────────────────────────────────")
summary = df.groupby("year").agg(
    transactions=("transaction_id", "count"),
    avg_price_sqft=("price_per_sqft_aed", "mean"),
    avg_total_price=("total_price_aed", "mean"),
    avg_yield=("rental_yield_pct", "mean"),
).round(2)
print(summary.to_string())

print("\n── Average Price/sqft by Area (all years) ─────────────")
area_summary = (
    df.groupby("area")["price_per_sqft_aed"]
    .mean()
    .sort_values(ascending=False)
    .round(2)
)
print(area_summary.to_string())

# ── 7. CHART 1 — Avg Price/sqft Over Years ───────────────────────────────────
yearly = df.groupby("year")["price_per_sqft_aed"].mean().reset_index()

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(yearly["year"], yearly["price_per_sqft_aed"],
        marker="o", linewidth=2.5, color="#1F4E79", markersize=8)
ax.fill_between(yearly["year"], yearly["price_per_sqft_aed"],
                alpha=0.12, color="#1F4E79")
for _, row in yearly.iterrows():
    ax.annotate(f"AED {row['price_per_sqft_aed']:,.0f}",
                xy=(row["year"], row["price_per_sqft_aed"]),
                xytext=(0, 12), textcoords="offset points",
                ha="center", fontsize=9, color="#1F4E79", fontweight="bold")
ax.set_title("Dubai Average Property Price per sqft (2020–2024)", fontsize=13, fontweight="bold")
ax.set_xlabel("Year"); ax.set_ylabel("AED per sqft")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"AED {x:,.0f}"))
ax.set_xticks(yearly["year"])
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/01_price_trend.png")
plt.close()
print("\n✓ Chart 1 saved: price trend over years")

# ── 8. CHART 2 — Avg Price/sqft by Area (bar) ───────────────────────────────
area_avg = df.groupby("area")["price_per_sqft_aed"].mean().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(10, 5))
bars = ax.bar(area_avg.index, area_avg.values,
              color=sns.color_palette("Blues_d", len(area_avg)))
ax.set_title("Average Price per sqft by Area", fontsize=13, fontweight="bold")
ax.set_ylabel("AED per sqft")
ax.set_xticklabels(area_avg.index, rotation=35, ha="right", fontsize=9)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"AED {x:,.0f}"))
for bar in bars:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 20,
            f"{bar.get_height():,.0f}", ha="center", va="bottom", fontsize=8)
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/02_price_by_area.png")
plt.close()
print("✓ Chart 2 saved: price by area")

# ── 9. CHART 3 — Rental Yield by Area ───────────────────────────────────────
yield_area = df.groupby("area")["rental_yield_pct"].mean().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(10, 5))
colors = ["#1F4E79" if v >= yield_area.median() else "#A8C4E0" for v in yield_area.values]
ax.barh(yield_area.index, yield_area.values, color=colors)
ax.set_title("Average Rental Yield by Area (%)", fontsize=13, fontweight="bold")
ax.set_xlabel("Rental Yield (%)")
ax.axvline(yield_area.median(), color="red", linestyle="--", linewidth=1.2, label=f"Median: {yield_area.median():.1f}%")
ax.legend()
for i, v in enumerate(yield_area.values):
    ax.text(v + 0.05, i, f"{v:.2f}%", va="center", fontsize=9)
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/03_rental_yield.png")
plt.close()
print("✓ Chart 3 saved: rental yield by area")

# ── 10. CHART 4 — Transactions by Property Type & Year ──────────────────────
pivot = df.groupby(["year", "property_type"]).size().unstack(fill_value=0)

fig, ax = plt.subplots(figsize=(9, 5))
pivot.plot(kind="bar", ax=ax, color=["#1F4E79", "#2E75B6", "#9DC3E6"],
           edgecolor="white", width=0.7)
ax.set_title("Transaction Volume by Property Type & Year", fontsize=13, fontweight="bold")
ax.set_xlabel("Year"); ax.set_ylabel("Number of Transactions")
ax.set_xticklabels(pivot.index, rotation=0)
ax.legend(title="Property Type")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/04_transactions_by_type.png")
plt.close()
print("✓ Chart 4 saved: transactions by type")

# ── 11. CHART 5 — Price Distribution Heatmap ─────────────────────────────────
heat_data = df.groupby(["area", "year"])["price_per_sqft_aed"].mean().unstack()

fig, ax = plt.subplots(figsize=(10, 6))
sns.heatmap(heat_data, annot=True, fmt=".0f", cmap="Blues",
            linewidths=0.5, ax=ax,
            cbar_kws={"label": "Avg AED/sqft"})
ax.set_title("Price per sqft Heatmap — Area × Year", fontsize=13, fontweight="bold")
ax.set_xlabel("Year"); ax.set_ylabel("")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/05_heatmap.png")
plt.close()
print("✓ Chart 5 saved: heatmap")

# ── 12. KEY INSIGHTS ─────────────────────────────────────────────────────────
print("\n" + "=" * 55)
print("  KEY INSIGHTS")
print("=" * 55)

top_area = area_avg.idxmax()
top_yield = yield_area.idxmax()
fastest_growth_area = (
    df[df["year"].isin([2020, 2024])]
    .groupby(["area", "year"])["price_per_sqft_aed"].mean()
    .unstack()
    .assign(growth=lambda x: ((x[2024] - x[2020]) / x[2020]) * 100)
    ["growth"].idxmax()
)
yoy = summary["avg_price_sqft"].pct_change().mul(100).round(1)

print(f"\n• Most expensive area     : {top_area} ({area_avg[top_area]:,.0f} AED/sqft)")
print(f"• Best rental yield area  : {top_yield} ({yield_area[top_yield]:.2f}%)")
print(f"• Fastest growing area    : {fastest_growth_area} (2020→2024)")
print(f"• Year-on-year price growth:")
for yr, pct in yoy.dropna().items():
    print(f"    {yr}: {'+' if pct>0 else ''}{pct}%")
print(f"\n• Total transactions analyzed: {len(df):,}")
print(f"• Avg transaction value     : AED {df['total_price_aed'].mean():,.0f}")
print(f"\nAll charts saved to ./{OUTPUT_DIR}/")
print("=" * 55)
