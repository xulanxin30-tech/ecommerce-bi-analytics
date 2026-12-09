# 电商经营数据分析与商业智能可视化项目
# E-commerce Business Analytics & BI Visualization

> 计算机科学 × 商务分析 综合实践项目 / A Computer Science × Business Analytics project

本项目面向电商经营场景，从数据清洗、SQL 分析到 Power BI 可视化，构建一套可演示的经营分析体系，并输出可交互的 HTML 数据看板。

This project builds an end-to-end, demonstrable business analytics workflow for an e-commerce operation, covering data cleaning, SQL analysis, Power BI visualization, and an interactive HTML dashboard.

## 项目内容 / Project Highlights

- **Python & Pandas**：对销售、订单及客户数据进行清洗、整合与探索性分析。
  - Clean, integrate, and explore sales, order, and customer data with Python and Pandas.
- **SQL**：完成多表关联、销售趋势、客户分层及产品表现分析。
  - Perform multi-table joins, sales trends, customer segmentation, and product performance analysis with SQL.
- **Power BI**：搭建经营分析 Dashboard，追踪销售额、订单量、客单价、毛利率等核心指标。
  - Build a management dashboard in Power BI tracking revenue, order volume, average order value, and gross margin.
- **业务洞察**：从产品、客户及时间维度识别经营表现差异，形成数据分析报告与业务优化建议。
  - Identify performance gaps across product, customer, and time dimensions, and deliver an analytics report with optimization recommendations.

## 技术栈 / Tech Stack

| 能力 / Capability | 工具 / Tools |
| --- | --- |
| 数据清洗与 EDA / Data cleaning & EDA | Python, Pandas, NumPy |
| 关系型分析 / Relational analytics | SQL (PostgreSQL / MySQL compatible) |
| 商业智能可视化 / BI visualization | Power BI |
| 交互式演示 / Interactive demo | HTML5, CSS3, JavaScript (no external dependencies) |

## 目录结构 / Directory Structure

```
.
├── README.md            # 项目说明（中英双语）/ Project README (Bilingual)
├── index.html           # GitHub Pages 在线演示入口 / GitHub Pages live demo entry
├── dashboard.html       # 可交互 HTML 数据看板 / Interactive HTML dashboard
├── data/                # 示例数据与数据字典 / Sample data & data dictionary
├── src/
│   └── analysis.py      # Python + Pandas 分析示例 / Python + Pandas analysis
├── sql/
│   └── queries.sql      # SQL 分析查询 / SQL analytics queries
└── docs/
    └── powerbi.md       # Power BI 建模与看板说明 / Power BI modeling guide
```

## 快速开始 / Quick Start

### 在线演示 / Live Demo

GitHub Pages 已启用，无需本地部署，直接在浏览器访问：

GitHub Pages is enabled — no local deployment needed. Open the live demo in your browser:

**https://xulanxin30-tech.github.io/ecommerce-bi-analytics/**

### 本地预览 HTML 看板 / Preview the HTML dashboard

也可以直接在浏览器中打开 [dashboard.html](./dashboard.html) 或 [index.html](./index.html) 进行本地演示。

You can also open [dashboard.html](./dashboard.html) or [index.html](./index.html) directly in a browser for local demo.

### 运行 Python 分析 / Run the Python analysis

```bash
python -m pip install pandas
python src/analysis.py
```

### 执行 SQL 分析 / Run the SQL queries

将 `sql/queries.sql` 导入你的数据库环境（PostgreSQL / MySQL 等）执行。

Load `sql/queries.sql` into your database environment (PostgreSQL / MySQL, etc.) and execute.

## 核心指标 / Key Metrics

- 销售额 / Revenue
- 订单量 / Order Volume
- 客单价 / Average Order Value (AOV)
- 毛利率 / Gross Margin

## 业务与计算机交叉点 / Business × Computing Focus

本项目强调“数据技术”与“商业决策”的双向结合：
This project emphasizes the two-way connection between data technology and business decision-making:

- 用工程化方法保证数据质量与分析可复现 / Engineering rigor for data quality and reproducibility
- 用指标体系把技术结果转化为经营语言 / Translating technical results into business metrics
- 用可视化与交互降低业务沟通成本 / Reducing business communication cost through visualization

## 许可 / License

MIT License
