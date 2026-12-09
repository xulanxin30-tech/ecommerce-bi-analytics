# 数据字典 / Data Dictionary

> 对齐《香港电商 BI 系统蓝图》V1.0：多币种业财一体、四流比对、利润穿透。

## 事实表 / Fact Tables

### 订单与订单明细 / Orders & Order Items

| 字段 / Field | 类型 / Type | 说明 / Description |
| --- | --- | --- |
| order_id | string | 订单唯一编号 / Unique order ID |
| customer_id | string | 客户编号 / Customer ID |
| order_date | date | 下单日期 / Order date |
| channel | string | 销售渠道（HKTVmall / Shopify / Amazon / 天猫国际 / Shopee）/ Sales channel |
| region | string | 区域（港岛 / 九龙 / 新界）/ Region |
| currency | string | 订单币种（HKD / USD / CNY）/ Order currency |
| product_id | string | 产品编号 / Product ID |
| quantity | integer | 购买数量 / Quantity |
| unit_price | decimal | 单价（订单币种）/ Unit price (order currency) |
| ad_cost | decimal | 广告费（原始币种）/ Ad cost (order currency) |
| payment_fee | decimal | 支付手续费 / Payment fee |
| fx_loss | decimal | 汇兑损失 / FX loss |
| revenue_hkd | decimal | 销售额折算港币 = 数量 × 单价 × 汇率 / Revenue in HKD |

### 利润穿透成本项 / Profit Penetration Costs

| 字段 / Field | 说明 / Description |
| --- | --- |
| product_cost | 商品成本 / Product cost |
| first_mile | 头程运费 / First-mile freight |
| commission | 平台佣金 / Platform commission |
| ad_cost | 广告费 / Ad cost |
| payment_fee | 支付手续费 / Payment fee |
| fx_loss | 汇兑损失 / FX loss |
| real_profit | 真实毛利 = 售价 − 上述全部成本 / Real profit = price − all costs |

真实毛利口径：`real_profit = revenue − product_cost − first_mile − commission − ad_cost − payment_fee − fx_loss`

## 维度表 / Dimension Tables

| 表 / Table | 关键字段 / Key Fields | 说明 / Description |
| --- | --- | --- |
| Customers | customer_id, customer_name, region, segment | 客户维度（RFM 分层）/ Customer dimension |
| Products | product_id, product_name, category, cost, hs_code | 产品维度（含 HS 编码）/ Product dimension |
| Date | date, month, quarter, year | 时间维度 / Time dimension |
| Channels | channel_id, channel_name, platform_type | 渠道维度 / Channel dimension |
| FxRates | currency, rate_to_hkd, biz_date | 汇率维度（业务日锁定）/ FX rate dimension |

## 对账与财务表 / Reconciliation & Finance Tables

| 表 / Table | 关键字段 / Key Fields | 说明 / Description |
| --- | --- | --- |
| customs_declarations | decl_id, order_id, decl_qty, decl_amt, hs_code, weight, currency | 报关单 / Customs declaration |
| outbound | order_id, outbound_qty | 出库单 / Outbound note |
| invoices | order_id, invoice_amt_hkd, currency | 商业发票 / Commercial invoice |
| receipts | order_id, receipt_amt_hkd, currency, fx_rate | 收汇流水 / Receipt |
| accounts_receivable | ar_id, customer_id, due_date, amount_hkd | 应收台账 / AR ledger |
| accounts_payable | ap_id, supplier_id, due_date, amount_hkd | 应付台账 / AP ledger |
| remittances | rem_id, bank, swift, payee, currency, amount, fx_rate, purpose, contract_no | 对外汇款记录 / Outward remittance |

## 核心指标口径 / Metric Definitions

- **GMV 成交总额**：`SUM(revenue_hkd)`
- **订单量 Order Volume**：`DISTINCTCOUNT(order_id)`
- **客单价 AOV**：`GMV ÷ 订单量 / GMV ÷ Order Volume`
- **真实毛利率 Real Margin**：`SUM(real_profit) ÷ SUM(revenue_hkd)`
- **转化率 Conversion**：`订单量 ÷ 访客数 / Orders ÷ Visits`
- **广告 ACoS**：`广告费 ÷ GMV / Ad cost ÷ GMV`
- **广告 ROI**：`GMV ÷ 广告费 / GMV ÷ Ad cost`
- **退货率 Return Rate**：`退货数 ÷ 订单量 / Returns ÷ Orders`
- **应收账龄 AR Aging**：按到期日分桶 30 / 60 / 90+
