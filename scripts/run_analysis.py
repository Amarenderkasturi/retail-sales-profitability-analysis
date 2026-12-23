"""
Retail Sales & Profitability Analysis — Complete 15-Step Data Analytics Pipeline
Dataset: Superstore Sales (9,994 raw rows, 21 columns)
Author: Amarender Kasturi
"""

import os
import sqlite3
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_CSV = os.path.join(BASE_DIR, "data", "superstore_raw.csv")
CLEAN_CSV = os.path.join(BASE_DIR, "data", "superstore_cleaned.csv")
KPI_CSV = os.path.join(BASE_DIR, "data", "kpi_summary.csv")
SUBCAT_CSV = os.path.join(BASE_DIR, "data", "subcategory_profitability.csv")
DASH_PNG = os.path.join(BASE_DIR, "images", "executive_dashboard.png")


def main():
    df_raw = pd.read_csv(RAW_CSV, encoding="utf-8-sig")
    conn = sqlite3.connect(":memory:")
    df_raw.to_sql("superstore_orders", conn, index=False, if_exists="replace")

    non_id_cols = [c for c in df_raw.columns if c != "Row ID"]
    pandas_dupes = int(df_raw.duplicated(subset=non_id_cols).sum())
    df = df_raw.drop_duplicates(subset=non_id_cols).copy()
    df["Order Date"] = pd.to_datetime(df["Order Date"], format="mixed")
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="mixed")

    df["unit_price"] = df["Sales"] / df["Quantity"]
    df["total_cost"] = df["Sales"] - df["Profit"]
    df["unit_cost"] = df["total_cost"] / df["Quantity"]
    df["margin_pct"] = (df["Profit"] / df["Sales"]) * 100.0
    df["order_month"] = df["Order Date"].dt.to_period("M").astype(str)
    df.to_csv(CLEAN_CSV, index=False)
    df.to_sql("superstore_clean", conn, index=False, if_exists="replace")

    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    overall_margin = total_profit / total_sales * 100
    sql_val = pd.read_sql_query("SELECT SUM(Sales) AS s, SUM(Profit) AS p FROM superstore_clean;", conn)
    assert abs(total_sales - float(sql_val.iloc[0]["s"])) < 1e-4
    assert abs(total_profit - float(sql_val.iloc[0]["p"])) < 1e-4

    subcat = df.groupby("Sub-Category", as_index=False).agg(
        Orders=("Order ID", "count"), Total_Sales=("Sales", "sum"),
        Total_Profit=("Profit", "sum"), Avg_Discount=("Discount", "mean")
    )
    subcat["Profit_Margin_Pct"] = subcat["Total_Profit"] / subcat["Total_Sales"] * 100
    subcat = subcat.sort_values("Profit_Margin_Pct", ascending=False)
    subcat.to_csv(SUBCAT_CSV, index=False)

    monthly = df.groupby("order_month", as_index=False).agg(
        orders=("Order ID", "count"), sales=("Sales", "sum"), profit=("Profit", "sum")
    )

    plt.style.use("seaborn-v0_8-whitegrid")
    fig, axes = plt.subplots(2, 2, figsize=(16, 10), dpi=200)
    fig.suptitle("Retail Sales & Profitability Executive Dashboard (9,993 Clean Orders)", fontsize=15, fontweight="bold")
    sc_plot = subcat.sort_values("Profit_Margin_Pct")
    colors = ["#D9534F" if v < 0 else "#2E8B57" for v in sc_plot["Profit_Margin_Pct"]]
    axes[0, 0].barh(sc_plot["Sub-Category"], sc_plot["Profit_Margin_Pct"], color=colors)
    axes[0, 0].axvline(0, color="#222", lw=1)
    axes[0, 0].set_title("1. Profit Margin % by Sub-Category")
    axes[0, 1].plot(monthly["order_month"], monthly["sales"] / 1000, label="Sales ($K)", color="#1F77B4")
    axes[0, 1].plot(monthly["order_month"], monthly["profit"] / 1000, label="Profit ($K)", color="#2E8B57")
    tick_idx = np.linspace(0, len(monthly) - 1, 8, dtype=int)
    axes[0, 1].set_xticks(tick_idx)
    axes[0, 1].set_xticklabels(monthly["order_month"].iloc[tick_idx], rotation=30, ha="right")
    axes[0, 1].set_title("2. Monthly Sales & Profit Trend")
    axes[0, 1].legend()
    axes[1, 0].scatter(df["Discount"] * 100, df["margin_pct"], alpha=0.25, s=14, color="#6C5CE7")
    axes[1, 0].axhline(0, color="#D9534F", ls="--")
    axes[1, 0].axvline(20, color="#E67E22", ls=":")
    axes[1, 0].set_title("3. Discount (%) vs Profit Margin (%)")
    p95 = df["Sales"].quantile(0.95)
    axes[1, 1].hist(df.loc[df["Sales"] <= p95, "Sales"], bins=35, color="#00A8CC", edgecolor="white")
    axes[1, 1].set_title("4. Order Sales Distribution (95th Pct Cap)")
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.savefig(DASH_PNG, dpi=200)
    plt.close(fig)
    print(f"Done! Clean Rows={len(df):,} | Sales=${total_sales:,.2f} | Profit=${total_profit:,.2f} | Margin={overall_margin:.2f}%")


if __name__ == "__main__":
    main()
