"""
香港电商经营数据分析 - Python + Pandas 分析示例
HK E-commerce Business Analytics - Python + Pandas example

用途：对香港电商的多币种销售、订单、渠道、客户数据进行清洗、整合与探索性分析，
并演示「利润穿透」与「四流对账」的指标口径。
Usage: clean, integrate, and explore multi-currency HK e-commerce sales, order,
channel and customer data, demonstrating profit penetration and four-flow reconciliation.

运行：
    python -m pip install pandas numpy
    python src/analysis.py

说明：若未提供真实 CSV，脚本会生成一份合成演示数据用于演示完整流程。
Note: if no real CSV is provided, a synthetic demo dataset is generated to
demonstrate the full workflow.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

# 汇率：1 单位外币 = 多少港币（HKD per unit）/ FX rate to HKD
FX_TO_HKD = {"HKD": 1.0, "USD": 7.80, "CNY": 1.08}

CHANNELS = ["hktvmall", "shopify", "amazon", "tmall", "shopee"]
REGIONS = ["港岛", "九龙", "新界"]
CATEGORIES = ["electronics", "apparel", "home", "beauty", "food"]
SEGMENTS = ["VIP", "Active", "Potential", "Dormant"]
CURRENCIES = ["HKD", "USD", "CNY"]

def build_demo_data(rows: int = 1500) -> pd.DataFrame:
    """生成香港电商合成演示数据，包含多币种、渠道、利润穿透成本项与对账字段。
    Generate synthetic HK e-commerce demo data with multi-currency, channel,
    profit-penetration cost items and reconciliation fields."""
    rng = np.random.default_rng(20251209)
    dates = pd.date_range("2025-01-01", "2025-12-31", freq="D")
    months = pd.period_range("2025-01", "2025-12", freq="M")

    df = pd.DataFrame({
        "order_date": rng.choice(dates, size=rows),
        "channel": rng.choice(CHANNELS, size=rows, p=[0.30, 0.18, 0.24, 0.16, 0.12]),
        "region": rng.choice(REGIONS, size=rows),
        "category": rng.choice(CATEGORIES, size=rows),
        "segment": rng.choice(SEGMENTS, size=rows),
        "currency": rng.choice(CURRENCIES, size=rows, p=[0.55, 0.30, 0.15]),
    })
    df["month"] = df["order_date"].dt.to_period("M")

    # 以港币为基准金额，再按币种保留原始币种金额
    gmv_hkd = rng.lognormal(mean=11.2, sigma=0.9, size=rows).round(2)
    df["fx_to_hkd"] = df["currency"].map(FX_TO_HKD)
    df["gmv"] = (gmv_hkd / df["fx_to_hkd"]).round(2)          # 原始币种 GMV
    df["gmv_hkd"] = gmv_hkd

    # 利润穿透成本项（港币口径）
    df["product_cost"] = (df["gmv_hkd"] * rng.uniform(0.42, 0.58, rows)).round(2)
    df["first_mile"] = (df["gmv_hkd"] * rng.uniform(0.04, 0.09, rows)).round(2)
    df["commission"] = (df["gmv_hkd"] * rng.uniform(0.06, 0.13, rows)).round(2)
    df["ad_cost"] = (df["gmv_hkd"] * rng.uniform(0.07, 0.15, rows)).round(2)
    df["payment_fee"] = (df["gmv_hkd"] * rng.uniform(0.015, 0.035, rows)).round(2)
    df["fx_loss"] = (df["gmv_hkd"] * rng.uniform(0.003, 0.025, rows)).round(2)
    df["real_profit"] = (
        df["gmv_hkd"] - df["product_cost"] - df["first_mile"]
        - df["commission"] - df["ad_cost"] - df["payment_fee"] - df["fx_loss"]
    ).round(2)

    df["visits"] = (gmv_hkd / rng.uniform(20, 45, rows)).round(0).astype(int)
    df["orders"] = (gmv_hkd / rng.uniform(160, 320, rows)).round(0).astype(int)
    df["returns"] = (df["orders"] * rng.uniform(0.02, 0.08, rows)).round(0).astype(int)

    # 四流对账字段：报关单 / 订单 / 出库单 数量与金额（模拟不一致）
    df["decl_qty"] = df["orders"]
    df["order_qty"] = df["orders"]
    df["outbound_qty"] = df["orders"]
    df["invoice_amt_hkd"] = df["gmv_hkd"]
    df["receipt_amt_hkd"] = (df["gmv_hkd"] * rng.uniform(0.97, 1.0, rows)).round(2)
    return df


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """数据清洗：处理缺失值、异常值与重复记录。
    Data cleaning: handle missing values, outliers, and duplicates."""
    df = df.drop_duplicates()
    df = df.dropna(subset=["gmv_hkd", "order_date", "currency"])
    df = df[df["gmv_hkd"] > 0]
    df = df[df["orders"] > 0]
    df["real_margin"] = df["real_profit"] / df["gmv_hkd"]
    return df


def kpis(df: pd.DataFrame) -> dict:
    """核心经营指标（港币口径）：GMV、订单量、客单价、真实毛利率、转化率、ACoS/ROI、退货率。
    Core metrics (HKD): GMV, orders, AOV, real margin, conversion, ACoS/ROI, return rate."""
    gmv = df["gmv_hkd"].sum()
    orders = df["orders"].sum()
    visits = df["visits"].sum()
    ad_cost = df["ad_cost"].sum()
    real_profit = df["real_profit"].sum()
    return {
        "GMV 成交总额": gmv,
        "订单量 Orders": int(orders),
        "客单价 AOV": gmv / max(orders, 1),
        "真实毛利率 Real Margin": real_profit / gmv,
        "转化率 Conversion": orders / max(visits, 1),
        "广告 ACoS": ad_cost / gmv,
        "广告 ROI": gmv / max(ad_cost, 1e-9),
        "退货率 Return Rate": df["returns"].sum() / max(orders, 1),
    }


def reconcile(df: pd.DataFrame) -> pd.DataFrame:
    """四流对账：比较报关单、销售订单、出库单、商业发票与收汇流水的量/额。
    Four-flow reconciliation: compare customs, order, outbound, invoice and receipt."""
    alerts = []
    qty_mismatch = df[(df["decl_qty"] != df["order_qty"]) | (df["order_qty"] != df["outbound_qty"])]
    amt_mismatch = df[df["invoice_amt_hkd"].round(0) != df["receipt_amt_hkd"].round(0)]
    for _, r in qty_mismatch.head(5).iterrows():
        alerts.append({"比对": "报关单<->销售订单<->出库单", "字段": "数量",
                       "单据值": r["decl_qty"], "实际值": r["outbound_qty"], "级别": "高"})
    for _, r in amt_mismatch.head(5).iterrows():
        alerts.append({"比对": "商业发票<->收汇流水", "字段": "金额(HKD)",
                       "单据值": r["invoice_amt_hkd"], "实际值": r["receipt_amt_hkd"], "级别": "中"})
    return pd.DataFrame(alerts if alerts else [{"比对": "无差异", "字段": "-", "单据值": "-", "实际值": "-", "级别": "正常"}])


def main() -> None:
    df = clean(build_demo_data())

    print("== 核心指标 / Core KPIs（港币口径 / HKD）==")
    for k, v in kpis(df).items():
        if isinstance(v, float):
            print(f"{k}: {v:,.4f}")
        else:
            print(f"{k}: {v:,}")

    print("\n== 月度销售趋势 / Monthly trend ==")
    trend = df.groupby("month", as_index=False)["gmv_hkd"].sum()
    print(trend.to_string(index=False))

    print("\n== 渠道表现 / Channel performance ==")
    ch = df.groupby("channel", as_index=False).agg(
        gmv=("gmv_hkd", "sum"), orders=("orders", "sum"),
        real_margin=("real_margin", "mean"),
    )
    print(ch.to_string(index=False))

    print("\n== 品类利润穿透 / Category profit penetration ==")
    cat = df.groupby("category", as_index=False).agg(
        gmv=("gmv_hkd", "sum"), real_profit=("real_profit", "sum"),
    )
    cat["real_margin"] = cat["real_profit"] / cat["gmv"]
    print(cat.to_string(index=False))

    print("\n== 客户分层 / Customer segmentation ==")
    seg = df.groupby("segment", as_index=False).agg(orders=("orders", "sum"), gmv=("gmv_hkd", "sum"))
    print(seg.to_string(index=False))

    print("\n== 四流对账预警 / Four-flow reconciliation alerts ==")
    print(reconcile(df).to_string(index=False))


if __name__ == "__main__":
    main()
