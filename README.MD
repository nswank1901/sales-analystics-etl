# Sales Analytics ETL & Power BI Dashboard

## Project Overview
This project demonstrates an end-to-end sales analytics pipeline, from raw data generation to business intelligence reporting. The goal was to simulate a real-world analytics workflow by generating transactional data, transforming it using Python, loading it into a relational database, and visualizing key insights in Power BI.

The project focuses on data correctness, clean transformations, analytical SQL, and clear business-oriented reporting.

---

## Tech Stack
- **Python** (pandas, numpy, faker)
- **SQL Server** 
- **Power BI**
- **Git**

---

## Data Pipeline Architecture

### 1. Data Generation
- Generated synthetic sales, product, and customer datasets using Python.
- Created realistic product names mapped to categories:
  - Electronics
  - Clothing
  - Home
  - Sports
  - Toys
- Exported raw data to CSV files to simulate upstream source systems.

### 2. Data Extraction
- Read raw CSV files into pandas DataFrames.
- Used robust path handling to ensure scripts run consistently regardless of execution location.

### 3. Data Transformation
- Removed duplicate records.
- Converted date fields to proper datetime formats.
- Merged sales, product, and customer datasets into a single analytics-ready table.
- Resolved schema conflicts (duplicate columns, naming consistency).
- Validated data types and column integrity.

### 4. Data Loading
- Designed and created a SQL Server database and fact-style table.
- Loaded transformed data into SQL Server using parameterized inserts via pyodbc.
- Implemented idempotent loading by clearing existing records before reload.
- Validated loaded data using SQL queries.

---

## Analytical SQL Queries
The following business questions were answered using SQL:

- Total revenue across all sales
- Total number of transactions
- Total quantity of items sold
- Revenue by product category
- Revenue by region
- Monthly revenue trends
- Top 10 products by revenue
- Revenue per customer
- Average Order Value (AOV)
- Top 5 products by revenue within each category
- Percentage of total revenue by category

These queries served as the foundation for Power BI visuals and KPIs.

---

## Power BI Dashboard
An interactive Power BI dashboard was built on top of the SQL Server data source, including:

### KPI Cards
- Total Revenue
- Total Orders
- Average Order Value (AOV)

### Visualizations
- Revenue by Category
- Monthly Revenue Trend
- Top 10 Products by Revenue
- Revenue by Region

The dashboard allows users to quickly identify high-performing categories, products, and regions, as well as observe sales trends over time.

---

## Key Learnings
- Designing and debugging an end-to-end ETL pipeline
- Handling schema mismatches between pandas DataFrames and SQL tables
- Writing analytical SQL queries using aggregations, window functions, and CTEs
- Understanding Power BI measures vs. columns
- Building clean, business-focused dashboards
- Validating data correctness at every stage of the pipeline

---

## How This Project Is Relevant
This project mirrors common responsibilities in Data Analyst, BI Analyst, and Junior Data Engineer roles, including:
- ETL development
- SQL-based analytics
- Data modeling
- KPI creation
- Business intelligence reporting

---

## Author
Built by Nicolas Swank