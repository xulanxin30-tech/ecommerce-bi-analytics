# 数据字典 / Data Dictionary

## 销售/订单事实表 / Sales & Orders Fact Tables

| 字段 / Field | 类型 / Type | 说明 / Description |
| --- | --- | --- |
| order_id | string | 订单唯一编号 / Unique order ID |
| customer_id | string | 客户编号 / Customer ID |
| order_date | date | 下单日期 / Order date |
| product_id | string | 产品编号 / Product ID |
| quantity | integer | 购买数量 / Quantity |
| unit_price | decimal | 单价 / Unit price |
| revenue | decimal | 销售额 = 数量 × 单价 / Revenue = quantity × unit price |
| cost | decimal | 成本 / Cost |

## 维度表 / Dimension Tables

| 表 / Table | 关键字段 / Key Fields | 说明 / Description |
| --- | --- | --- |
| Customers | customer_id, customer_name, region, segment | 客户维度 / Customer dimension |
| Products | product_id, product_name, category, cost | 产品维度 / Product dimension |
| Date | date, month, quarter, year | 时间维度 / Time dimension |

## 核心指标口径 / Metric Definitions

- **销售额 Revenue**：`SUM(revenue)`
- **订单量 Order Volume**：`DISTINCTCOUNT(order_id)`
- **客单价 AOV**：`销售额 / 订单量 / Revenue ÷ Order Volume`
- **毛利率 Gross Margin**：`(销售额 − 成本) / 销售额 / (Revenue − Cost) ÷ Revenue`
