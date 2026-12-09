# 香港电商经营数据分析与商业智能（BI）系统
# HK E-commerce Business Analytics & BI System

> 多币种业财一体 · 报关—订单—物流—收付款四流比对 · BI 驾驶舱
> Multi-currency biz-finance integration · Four-flow reconciliation · BI cockpit

本项目以香港为经营主体，把**报关—订单—物流—收付款**四流用比对引擎串联起来，通过 BI 驾驶舱呈现
**真实利润与资金风险**。覆盖多平台订单接入、多币种结算、应收应付、利润穿透、四流对账与资金头寸，
而非普通进销存工具。

This project builds an end-to-end business analytics system for a Hong Kong e-commerce
operation: it connects **customs declaration — order — logistics — payment** via a
reconciliation engine, and surfaces **true profit and fund risk** through a BI cockpit.
It covers multi-platform order ingestion, multi-currency settlement, AR/AP,
profit penetration, four-flow reconciliation and fund position — not a plain inventory tool.

## 项目内容 / Project Highlights

- **Python & Pandas**：对多币种销售、订单、渠道及客户数据进行清洗、整合与探索性分析，演示利润穿透与四流对账。
  - Clean, integrate and explore multi-currency sales, order, channel and customer data with Python and Pandas.
- **SQL**：完成多币种折算、月度 GMV、渠道表现、利润穿透、RFM 分层、四流比对与应收应付账龄分析。
  - Perform FX normalization, monthly GMV, channel performance, profit penetration, RFM segmentation, four-flow reconciliation and AR/AP aging in SQL.
- **Power BI**：搭建多币种业财一体 Dashboard，追踪 GMV、真实毛利、ACoS、转化率等核心指标。
  - Build a multi-currency, biz-finance integrated dashboard tracking GMV, real margin, ACoS, conversion and more.
- **交互式驾驶舱**：零依赖 HTML 看板，支持币种切换、渠道筛选、利润穿透、四流对账预警与资金头寸。
  - A zero-dependency HTML cockpit with currency switching, channel filtering, profit penetration, four-flow alerts and fund position.

## 技术栈 / Tech Stack

| 能力 / Capability | 工具 / Tools |
| --- | --- |
| 数据清洗与 EDA / Data cleaning & EDA | Python, Pandas, NumPy |
| 关系型分析 / Relational analytics | SQL（PostgreSQL / MySQL 兼容） |
| 商业智能可视化 / BI visualization | Power BI |
| 交互式演示 / Interactive demo | HTML5, CSS3, JavaScript（零外部依赖） |

## 目录结构 / Directory Structure

```
.
├── README.md                 # 项目说明（中英双语）/ Project README (Bilingual)
├── index.html                # 项目入口页 / Project landing page
├── dashboard.html            # 可交互 BI 驾驶舱 / Interactive BI cockpit
├── data/
│   └── data-dictionary.md    # 数据字典（多币种/渠道/对账）/ Data dictionary
├── src/
│   └── analysis.py           # Python + Pandas 分析示例 / Python + Pandas analysis
├── sql/
│   └── queries.sql           # SQL 分析查询 / SQL analytics queries
└── docs/
    ├── powerbi.md            # Power BI 建模与看板说明 / Power BI modeling guide
    └── blueprint-mapping.md  # 蓝图对齐与分期建设说明 / Blueprint alignment
```

## 快速开始 / Quick Start

### 在线演示 / Live Demo

GitHub Pages 已启用，无需本地部署，直接在浏览器访问：

GitHub Pages is enabled — no local deployment needed. Open the live demo in your browser:

**https://xulanxin30-tech.github.io/ecommerce-bi-analytics/**

### 本地预览驾驶舱 / Preview the BI cockpit

直接在浏览器中打开 [dashboard.html](./dashboard.html) 或从 [index.html](./index.html) 进入。

Open [dashboard.html](./dashboard.html) directly, or enter from [index.html](./index.html).

### 运行 Python 分析 / Run the Python analysis

```bash
python -m pip install pandas numpy
python src/analysis.py
```

### 执行 SQL 分析 / Run the SQL queries

将 `sql/queries.sql` 导入你的数据库环境（PostgreSQL / MySQL 等）执行。

Load `sql/queries.sql` into your database environment (PostgreSQL / MySQL, etc.) and execute.

## 核心指标 / Key Metrics

- GMV 成交总额 / Gross Merchandise Value
- 订单量 / Order Volume
- 客单价 / Average Order Value (AOV)
- 真实毛利率（利润穿透）/ Real Gross Margin (Profit Penetration)
- 转化率 / Conversion Rate
- 广告 ACoS / ROI / Ad Cost of Sales / Return on Ad Spend
- 退货率 / Return Rate

## 业务与技术交叉点 / Business × Computing Focus

- 用工程化方法保证数据质量与分析可复现 / Engineering rigor for data quality and reproducibility
- 用指标体系把技术结果转化为经营语言 / Translating technical results into business metrics
- 用可视化与交互降低业务沟通成本 / Reducing business communication cost through visualization

## 蓝图对齐 / Blueprint Alignment

本项目按《香港电商 BI 系统蓝图》V1.0 优化，功能覆盖与分期建设映射详见
[docs/blueprint-mapping.md](./docs/blueprint-mapping.md)。

## 许可 / License

MIT License
