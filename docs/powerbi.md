# Power BI 建模与看板说明 / Power BI Modeling & Dashboard Guide

> 对齐《香港电商 BI 系统蓝图》V1.0：多币种、利润穿透、四流比对、应收应付。

## 数据模型 / Data Model

建议建立以下事实表与维度表（星型模型）：

- 事实表 / Fact tables：`Orders`（订单）、`OrderItems`（订单明细）、`AR/AP`（应收应付）、`Remittances`（对外汇款）
- 维度表 / Dimension tables：`Customers`（客户）、`Products`（产品，含 HS 编码）、`Channels`（渠道）、`Date`（日期）、`FxRates`（汇率）

关系 / Relationships：

- `Orders[order_id]` 1 — * `OrderItems[order_id]`
- `Orders[customer_id]` 1 — 1 `Customers[customer_id]`
- `OrderItems[product_id]` 1 — 1 `Products[product_id]`
- `Orders[channel]` 1 — 1 `Channels[channel]`
- `Orders[order_date]` 1 — 1 `Date[date]`
- `Orders[currency]` 1 — 1 `FxRates[currency]`（按业务日 `biz_date` 关联，锁定汇率）

## 核心 DAX 指标 / Core DAX Measures

```dax
GMV 成交总额 = SUM(OrderItems[revenue_hkd])
订单量 Order Volume = DISTINCTCOUNT(Orders[order_id])
客单价 AOV = DIVIDE([GMV 成交总额], [订单量 Order Volume], 0)

商品成本 Product Cost = SUM(Products[cost] * OrderItems[quantity])
头程 First Mile = SUM(Orders[first_mile])
平台佣金 Commission = SUM(Orders[commission])
广告费 Ad Cost = SUM(Orders[ad_cost])
支付手续费 Payment Fee = SUM(Orders[payment_fee])
汇损 FX Loss = SUM(Orders[fx_loss])

真实毛利 Real Profit = [GMV 成交总额] - [商品成本 Product Cost] - [头程 First Mile]
    - [平台佣金 Commission] - [广告费 Ad Cost] - [支付手续费 Payment Fee] - [汇损 FX Loss]
真实毛利率 Real Margin = DIVIDE([真实毛利 Real Profit], [GMV 成交总额], 0)

转化率 Conversion = DIVIDE([订单量 Order Volume], SUM(Orders[visits]), 0)
广告 ACoS = DIVIDE([广告费 Ad Cost], [GMV 成交总额], 0)
广告 ROI = DIVIDE([GMV 成交总额], [广告费 Ad Cost], 0)
退货率 Return Rate = DIVIDE(SUM(Orders[returns]), [订单量 Order Volume], 0)

应收净额 AR Net = SUM(AccountsReceivable[amount_hkd])
应付净额 AP Net = SUM(AccountsPayable[amount_hkd])
净资金头寸 Net Fund = SUM(Remittances[cash]) + [应收净额 AR Net] - [应付净额 AP Net]
```

## 看板布局 / Dashboard Layout

1. **KPI 卡片 / KPI cards**：GMV、订单量、客单价、真实毛利率。
2. **辅助指标 / Secondary metrics**：转化率、广告 ACoS、广告 ROI、退货率。
3. **趋势图 / Trend chart**：按月 GMV（港币口径）折线图。
4. **渠道分析 / Channel analysis**：渠道 GMV 占比与渠道真实毛利率。
5. **利润穿透 / Profit penetration**：售价 → 商品成本/头程/佣金/广告/支付手续费/汇损 → 真实毛利。
6. **客户分析 / Customer analysis**：RFM 分层与区域（港岛/九龙/新界）分布。
7. **资金头寸 / Fund position**：现金、应收净额、应付净额、净资金头寸。
8. **对账明细 / Reconciliation**：报关单 ↔ 订单 ↔ 出库单 ↔ 发票 ↔ 收汇流水差异明细。

## 交互与发布 / Interactions & Publishing

- 使用切片器（币种、时间范围、渠道、区域）实现联动筛选。
- Use slicers (currency, time range, channel, region) for linked filtering.
- 发布到 Power BI Service，或导出为 PDF / PPT 用于汇报。
- Publish to Power BI Service, or export to PDF / PPT for reporting.

## 与 HTML 看板的关系 / Relationship to the HTML Dashboard

`dashboard.html` 是零依赖、可直接在浏览器演示的交互版本，覆盖多币种、利润穿透、四流对账与资金头寸；
Power BI 版本面向正式经营汇报与更细粒度的数据建模。

The dependency-free `dashboard.html` is a browser-ready interactive version covering
multi-currency, profit penetration, four-flow reconciliation and fund position; the
Power BI version is intended for formal business reporting and finer-grained modeling.
