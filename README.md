# Banking Loan Risk Analytics using Databricks

## Project Overview

This project focuses on analyzing banking loan data to understand loan portfolio performance, repayment behavior, overdue risks, and collection efficiency using **Databricks, PySpark, and SQL**.

The project follows the **Medallion Architecture (Bronze, Silver, and Gold)** to build an end-to-end data engineering and analytics pipeline.

## Technologies Used

- Databricks
- PySpark
- SQL
- Delta Lake
- Auto Loader
- Lakeflow Spark Declarative Pipelines
- Medallion Architecture
- Databricks AI/BI Dashboards
- Unity Catalog

## Dataset Description

The project uses four CSV files containing synthetic banking loan data:

1. `customers.csv` – Customer information
2. `loans.csv` – Loan details and disbursement information
3. `repayments.csv` – EMI repayment transactions
4. `collections.csv` – Loan collection activities

## Project Architecture

The project follows a three-layer Medallion Architecture.

### 1. Bronze Layer

- Ingested raw CSV files using Databricks Auto Loader.
- Used PySpark for data ingestion.
- Added metadata columns for tracking source files and ingestion timestamps.
- Stored raw data in Delta tables.

### 2. Silver Layer

- Performed data cleaning and transformation.
- Handled null values and duplicate records.
- Applied data type conversions.
- Separated validated, cleaned, and rejected records.
- Created clean and rejected tables for all four datasets.

### 3. Gold Layer

Created four analytical tables using business-level transformations:

- `gold_portfolio_summary`
- `gold_repayment_performance`
- `gold_overdue_aging`
- `gold_collection_performance`

These tables support portfolio analysis, repayment monitoring, overdue risk analysis, and collection performance tracking.

## Dashboard Development

Created a Databricks AI/BI Dashboard with three analytical pages.

### Page 1: Portfolio Overview

- Total Loans
- Total Disbursed Amount
- Active Loans
- Defaulted Loans
- Monthly Disbursement Trend
- Loans by Loan Type
- Disbursed Amount by Branch
- Loan Status Distribution

### Page 2: Repayment Performance

- EMIs Due
- On-time Rate
- Collection Efficiency
- Outstanding Amount
- Monthly Collection Efficiency
- Outstanding Amount by Branch
- Outstanding Amount by Loan Type
- EMI Status Distribution

### Page 3: Overdue Risk and Collections

- Overdue Loans
- Overdue Amount
- Overdue Amount 90+ Days
- Resolution Rate
- Overdue Amount by Aging Bucket
- Overdue Amount by Branch and Loan Type
- Overdue Amount by Credit Band
- Collection Outcomes by Agent

## Key Learning Outcomes

- Implemented an end-to-end data pipeline using Databricks.
- Practiced PySpark transformations and SQL analytics.
- Worked with Auto Loader and Delta Lake.
- Implemented Bronze, Silver, and Gold layers.
- Applied data quality checks and record validation.
- Built business-focused dashboards for loan risk analysis.

## Repository Structure

```text
Banking-Loan-Risk-Analytics/
│
├── transformations/
│   ├── Bronze_Layer.py
│   ├── Silver_Layer.py
│   └── Gold_Layer.py
│
├── datasets/
│   ├── customers.csv
│   ├── loans.csv
│   ├── repayments.csv
│   └── collections.csv
│
├── screenshots/
│
└── README.md
```

## Conclusion

This project demonstrates an end-to-end banking loan risk analytics workflow, from raw data ingestion to data transformation and business intelligence dashboards. It provides insights into loan portfolio health, repayment performance, overdue exposure, and collection effectiveness using Databricks.

---

**Project Domain:** Banking and Financial Analytics  
**Architecture:** Medallion Architecture  
**Platform:** Databricks
