# Power BI 建模与看板说明 / Power BI Modeling & Dashboard Guide

## 数据模型 / Data Model

建议建立以下事实表与维度表：

It is recommended to build the following fact tables and dimension tables:

- 事实表 / Fact tables：`Orders`（订单）、`OrderItems`（订单明细）
- 维度表 / Dimension tables：`Customers`（客户）、`Products`（产品）、`Date`（日期）

关系 / Relationships：

- `Orders[order_id]` 1 — * `OrderItems[order_id]`
- `Orders[customer_id]` 1 — 1 `Customers[customer_id]`
- `OrderItems[product_id]` 1 — 1 `Products[product_id]`
- `Orders[order_date]` 1 — 1 `Date[date]`

## 核心 DAX 指标 / Core DAX Measures

```dax
销售额 Revenue = SUM(OrderItems[revenue])
订单量 Order Volume = DISTINCTCOUNT(Orders[order_id])
客单价 AOV = DIVIDE([销售额 Revenue], [订单量 Order Volume], 0)
毛利 Gross Profit = [销售额 Revenue] - SUM(Products[cost] * OrderItems[quantity])
毛利率 Gross Margin = DIVIDE([毛利 Gross Profit], [销售额 Revenue], 0)
```

## 看板布局 / Dashboard Layout

1. **KPI 卡片 / KPI cards**：销售额、订单量、客单价、毛利率。
2. **趋势图 / Trend chart**：按月销售额折线图。
3. **品类分析 / Category analysis**：品类销售额柱状图。
4. **客户分析 / Customer analysis**：RFM 分层饼图与区域分布。
5. **明细表 / Detail table**：品类表现明细与洞察标签。

## 交互与发布 / Interactions & Publishing

- 使用切片器（时间范围、品类、区域）实现联动筛选。
- Use slicers (time range, category, region) for linked filtering.
- 发布到 Power BI Service，或导出为 PDF / PPT 用于汇报。
- Publish to Power BI Service, or export to PDF / PPT for reporting.

## 与 HTML 看板的关系 / Relationship to the HTML Dashboard

`dashboard.html` 是零依赖、可直接在浏览器演示的交互版本，用于快速预览分析框架；
Power BI 版本面向正式经营汇报与更细粒度的数据建模。

The dependency-free `dashboard.html` is a browser-ready interactive version for quick
preview; the Power BI version is intended for formal business reporting and finer-grained modeling.
