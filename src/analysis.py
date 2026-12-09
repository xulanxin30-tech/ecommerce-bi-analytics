"""
电商经营数据分析 - Python + Pandas 分析示例
E-commerce Business Analytics - Python + Pandas example

用途：对销售、订单、客户数据进行清洗、整合与探索性分析。
Usage: clean, integrate, and explore sales, order, and customer data.

运行：
    python -m pip install pandas numpy
    python src/analysis.py

说明：如果未提供真实 CSV，脚本会生成一份合成演示数据用于演示完整流程。
Note: if no real CSV is provided, a synthetic demo dataset is generated to
demonstrate the full workflow.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

# 可选：读取真实数据 / Optional: load real data
# df = pd.read_csv("data/sales.csv", parse_dates=["order_date"])


def build_demo_data(rows: int = 1200) -> pd.DataFrame:
    """生成合成演示数据，便于无真实数据时演示分析流程。
    Generate synthetic demo data to demonstrate the workflow without real data."""
    rng = np.random.default_rng(20251209)
    cats = ["electronics", "apparel", "home", "beauty", "food"]
    regions = ["华东", "华南", "华北", "西部"]
    segments = ["VIP", "Active", "Potential", "Dormant"]
    dates = pd.date_range("2025-01-01", "2025-12-31", freq="D")

    cat = rng.choice(cats, size=rows)
    region = rng.choice(regions, size=rows)
    segment = rng.choice(segments, size=rows)
    order_date = rng.choice(dates, size=rows)

    unit_price = rng.lognormal(mean=9.2, sigma=0.8, size=rows)
    quantity = rng.integers(1, 6, size=rows)
    revenue = unit_price * quantity
    cost = revenue * rng.uniform(0.62, 0.85, size=rows)

    return pd.DataFrame({
        "order_date": order_date,
        "category": cat,
        "region": region,
        "segment": segment,
        "unit_price": unit_price.round(2),
        "quantity": quantity,
        "revenue": revenue.round(2),
        "cost": cost.round(2),
    })


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """数据清洗：处理缺失值、异常值与重复记录。
    Data cleaning: handle missing values, outliers, and duplicates."""
    df = df.drop_duplicates()
    df = df.dropna(subset=["revenue", "cost", "order_date"])
    df = df[df["revenue"] > 0]
    df = df[df["quantity"] > 0]
    df["gross_profit"] = df["revenue"] - df["cost"]
    df["gross_margin"] = df["gross_profit"] / df["revenue"]
    df["month"] = df["order_date"].dt.to_period("M")
    return df


def kpis(df: pd.DataFrame) -> dict:
    """核心经营指标：销售额、订单量、客单价、毛利率。
    Core metrics: revenue, order volume, AOV, gross margin."""
    orders = df["order_date"].dt.date.nunique()
    return {
        "销售额 Revenue": df["revenue"].sum(),
        "订单量 Order Volume": df["order_id"].count() if "order_id" in df else len(df),
        "客单价 AOV": df["revenue"].sum() / max(orders, 1),
        "毛利率 Gross Margin": df["gross_profit"].sum() / df["revenue"].sum(),
    }


def main() -> None:
    df = build_demo_data()
    df = clean(df)

    print("== 核心指标 / Core KPIs ==")
    for k, v in kpis(df).items():
        print(f"{k}: {v:,.2f}")

    print("\n== 月度销售趋势 / Monthly trend ==")
    trend = df.groupby("month", as_index=False)["revenue"].sum()
    print(trend.to_string(index=False))

    print("\n== 品类表现 / Category performance ==")
    perf = df.groupby("category", as_index=False).agg(
        revenue=("revenue", "sum"),
        orders=("order_date", "nunique"),
        gross_margin=("gross_margin", "mean"),
    )
    print(perf.to_string(index=False))

    print("\n== 客户分层 / Customer segmentation ==")
    seg = df.groupby("segment", as_index=False).agg(
        revenue=("revenue", "sum"),
        orders=("order_date", "nunique"),
    )
    print(seg.to_string(index=False))


if __name__ == "__main__":
    main()
