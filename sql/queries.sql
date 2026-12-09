-- =====================================================================
-- 电商经营分析 SQL 查询 / E-commerce Business Analytics SQL Queries
-- 适用于 PostgreSQL / MySQL（按实际表结构调整字段）
-- Compatible with PostgreSQL / MySQL (adjust table/column names as needed)
-- =====================================================================

-- 1. 多表关联：销售明细整合 / Multi-table join: integrated sales detail
SELECT
    o.order_id,
    o.customer_id,
    c.customer_name,
    o.order_date,
    oi.product_id,
    p.product_name,
    p.category,
    oi.quantity,
    oi.unit_price,
    oi.quantity * oi.unit_price AS revenue,
    p.cost AS cost
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
JOIN customers c ON o.customer_id = c.customer_id;

-- 2. 销售趋势：按月汇总 / Sales trend: monthly aggregation
SELECT
    DATE_TRUNC('month', o.order_date) AS month,
    SUM(oi.quantity * oi.unit_price) AS revenue,
    COUNT(DISTINCT o.order_id) AS orders
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY DATE_TRUNC('month', o.order_date)
ORDER BY month;

-- 3. 客户分层：RFM 简化分层 / Customer segmentation: simplified RFM
SELECT
    c.customer_id,
    c.customer_name,
    MAX(o.order_date) AS last_order_date,
    COUNT(DISTINCT o.order_id) AS order_count,
    SUM(oi.quantity * oi.unit_price) AS total_revenue,
    CASE
        WHEN COUNT(DISTINCT o.order_id) >= 5 AND SUM(oi.quantity * oi.unit_price) >= 5000 THEN '高价值 VIP'
        WHEN COUNT(DISTINCT o.order_id) >= 2 THEN '活跃 Active'
        WHEN MAX(o.order_date) >= CURRENT_DATE - INTERVAL '90 days' THEN '潜力 Potential'
        ELSE '沉睡 Dormant'
    END AS segment
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.customer_id, c.customer_name
ORDER BY total_revenue DESC;

-- 4. 产品表现：品类指标 / Product performance: category metrics
SELECT
    p.category,
    SUM(oi.quantity * oi.unit_price) AS revenue,
    COUNT(DISTINCT o.order_id) AS orders,
    AVG(oi.unit_price) AS avg_price,
    (SUM(oi.quantity * oi.unit_price) - SUM(p.cost * oi.quantity))
        / SUM(oi.quantity * oi.unit_price) AS gross_margin
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue DESC;
