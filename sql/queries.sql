-- =====================================================================
-- 香港电商经营分析 SQL 查询 / HK E-commerce Business Analytics SQL Queries
-- 多币种业财一体 · 利润穿透 · 四流比对 / Multi-currency · Profit penetration · Four-flow reconciliation
-- 适用于 PostgreSQL / MySQL（按实际表结构与字段名调整）
-- Compatible with PostgreSQL / MySQL (adjust table/column names as needed)
-- 约定：金额统一折算为港币 HKD；汇率表 fx_rates(currency, rate_to_hkd, biz_date)
-- Convention: all amounts normalized to HKD via fx_rates(currency, rate_to_hkd, biz_date)
-- =====================================================================

-- 0. 汇率折算：业务日锁定汇率 / FX conversion with business-date locked rate
--    SELECT biz_date, currency, rate_to_hkd FROM fx_rates ORDER BY biz_date DESC;

-- 1. 多表关联：多币种销售明细（折算港币）/ Multi-table join with FX to HKD
SELECT
    o.order_id,
    o.customer_id,
    c.customer_name,
    o.order_date,
    o.channel,
    o.region,
    oi.product_id,
    p.product_name,
    p.category,
    oi.quantity,
    oi.unit_price,
    o.currency,
    oi.quantity * oi.unit_price * fx.rate_to_hkd AS revenue_hkd,
    p.cost * oi.quantity * fx.rate_to_hkd AS product_cost_hkd
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
JOIN customers c ON o.customer_id = c.customer_id
JOIN fx_rates fx ON fx.currency = o.currency AND fx.biz_date = o.order_date;

-- 2. 销售趋势：按月 GMV（港币）/ Monthly GMV trend (HKD)
SELECT
    DATE_TRUNC('month', o.order_date) AS month,
    SUM(oi.quantity * oi.unit_price * fx.rate_to_hkd) AS gmv_hkd,
    COUNT(DISTINCT o.order_id) AS orders
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN fx_rates fx ON fx.currency = o.currency AND fx.biz_date = o.order_date
GROUP BY DATE_TRUNC('month', o.order_date)
ORDER BY month;

-- 3. 渠道表现：GMV、订单量、真实毛利 / Channel performance with real profit
SELECT
    o.channel,
    SUM(oi.quantity * oi.unit_price * fx.rate_to_hkd) AS gmv_hkd,
    COUNT(DISTINCT o.order_id) AS orders,
    (SUM(oi.quantity * oi.unit_price * fx.rate_to_hkd)
     - SUM(p.cost * oi.quantity * fx.rate_to_hkd)
     - SUM(o.ad_cost * fx.rate_to_hkd)
     - SUM(o.payment_fee * fx.rate_to_hkd)
     - SUM(o.fx_loss * fx.rate_to_hkd)) / SUM(oi.quantity * oi.unit_price * fx.rate_to_hkd) AS real_margin
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
JOIN fx_rates fx ON fx.currency = o.currency AND fx.biz_date = o.order_date
GROUP BY o.channel
ORDER BY gmv_hkd DESC;

-- 4. 利润穿透：按品类拆解售价→真实毛利 / Profit penetration by category
SELECT
    p.category,
    SUM(oi.quantity * oi.unit_price * fx.rate_to_hkd) AS gmv_hkd,
    SUM(p.cost * oi.quantity * fx.rate_to_hkd) AS product_cost,
    SUM(o.first_mile * fx.rate_to_hkd) AS first_mile,
    SUM(o.commission * fx.rate_to_hkd) AS commission,
    SUM(o.ad_cost * fx.rate_to_hkd) AS ad_cost,
    SUM(o.payment_fee * fx.rate_to_hkd) AS payment_fee,
    SUM(o.fx_loss * fx.rate_to_hkd) AS fx_loss,
    (SUM(oi.quantity * oi.unit_price * fx.rate_to_hkd)
     - SUM(p.cost * oi.quantity * fx.rate_to_hkd)
     - SUM(o.first_mile * fx.rate_to_hkd)
     - SUM(o.commission * fx.rate_to_hkd)
     - SUM(o.ad_cost * fx.rate_to_hkd)
     - SUM(o.payment_fee * fx.rate_to_hkd)
     - SUM(o.fx_loss * fx.rate_to_hkd)) AS real_profit
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
JOIN fx_rates fx ON fx.currency = o.currency AND fx.biz_date = o.order_date
GROUP BY p.category
ORDER BY gmv_hkd DESC;

-- 5. 客户分层：RFM 简化分层 / Customer segmentation (simplified RFM)
SELECT
    c.customer_id,
    c.customer_name,
    MAX(o.order_date) AS last_order_date,
    COUNT(DISTINCT o.order_id) AS order_count,
    SUM(oi.quantity * oi.unit_price * fx.rate_to_hkd) AS total_revenue_hkd,
    CASE
        WHEN COUNT(DISTINCT o.order_id) >= 5 AND SUM(oi.quantity * oi.unit_price * fx.rate_to_hkd) >= 50000 THEN '高价值 VIP'
        WHEN COUNT(DISTINCT o.order_id) >= 2 THEN '活跃 Active'
        WHEN MAX(o.order_date) >= CURRENT_DATE - INTERVAL '90 days' THEN '潜力 Potential'
        ELSE '沉睡 Dormant'
    END AS segment
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN customers c ON o.customer_id = c.customer_id
JOIN fx_rates fx ON fx.currency = o.currency AND fx.biz_date = o.order_date
GROUP BY c.customer_id, c.customer_name
ORDER BY total_revenue_hkd DESC;

-- 6. 四流对账：报关单 ↔ 销售订单 ↔ 出库单 ↔ 商业发票 ↔ 收汇流水
--    Four-flow reconciliation across customs, order, outbound, invoice and receipt
SELECT
    cd.order_id,
    cd.decl_qty,
    o.order_qty,
    ob.outbound_qty,
    inv.invoice_amt_hkd,
    rec.receipt_amt_hkd,
    CASE
        WHEN cd.decl_qty <> o.order_qty OR o.order_qty <> ob.outbound_qty THEN '数量不一致 / Qty mismatch'
        WHEN ABS(inv.invoice_amt_hkd - rec.receipt_amt_hkd) > 0 THEN '金额不一致 / Amount mismatch'
        WHEN cd.hs_code <> p.hs_code THEN 'HS 编码不一致 / HS code mismatch'
        ELSE '一致 / Matched'
    END AS status
FROM customs_declarations cd
JOIN orders o ON cd.order_id = o.order_id
JOIN outbound ob ON cd.order_id = ob.order_id
JOIN invoices inv ON cd.order_id = inv.order_id
JOIN receipts rec ON cd.order_id = rec.order_id
JOIN order_items oi ON cd.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
WHERE cd.decl_qty <> o.order_qty
   OR o.order_qty <> ob.outbound_qty
   OR ABS(inv.invoice_amt_hkd - rec.receipt_amt_hkd) > 0
   OR cd.hs_code <> p.hs_code;

-- 7. 应收账龄：AR aging by due date / Receivables aging
SELECT
    CASE
        WHEN CURRENT_DATE - ar.due_date <= 30 THEN '30 天内 / Current'
        WHEN CURRENT_DATE - ar.due_date <= 60 THEN '31-60 天 / 31-60'
        WHEN CURRENT_DATE - ar.due_date <= 90 THEN '61-90 天 / 61-90'
        ELSE '90+ 天 / Over 90'
    END AS aging_bucket,
    SUM(ar.amount_hkd) AS ar_balance_hkd
FROM accounts_receivable ar
GROUP BY 1
ORDER BY ar_balance_hkd DESC;

-- 8. 应付对账：供应商账单 ↔ 采购订单差异 / AP reconciliation: supplier bill vs PO
SELECT
    s.supplier_name,
    s.bill_amt_hkd,
    po.order_amt_hkd,
    (s.bill_amt_hkd - po.order_amt_hkd) AS diff_hkd
FROM supplier_bills s
JOIN purchase_orders po ON s.po_id = po.po_id
WHERE ABS(s.bill_amt_hkd - po.order_amt_hkd) > 0
ORDER BY ABS(s.bill_amt_hkd - po.order_amt_hkd) DESC;
