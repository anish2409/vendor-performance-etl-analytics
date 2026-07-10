# Vendor Performance ETL and Analytics System

A data engineering and analytics project focused on analyzing vendor performance, inventory movement, sales behavior, delivery variance, and operational efficiency using Python, SQL, Pandas, relational databases, and Power BI.

This project demonstrates an end-to-end analytics workflow starting from raw business data ingestion to data transformation, SQL-based analysis, summary generation, reporting, and dashboard visualization.

---

## Project Overview

Vendor performance analysis is an important part of supply-chain and business operations. Organizations often work with multiple vendors, and it becomes necessary to track vendor efficiency, sales contribution, inventory movement, purchase patterns, and delivery-related performance.

This project was developed to convert raw vendor, sales, purchase, and inventory data into structured analytical outputs. The workflow includes data ingestion, data cleaning, database creation, SQL-based analysis, summary generation, exploratory data analysis, and Power BI dashboard reporting.

---

## Objectives

The main objectives of this project are:

- Build an end-to-end ETL pipeline for vendor and inventory data
- Store processed data in a structured relational database
- Analyze vendor-wise sales, purchases, and inventory performance
- Identify vendor contribution, cost trends, and operational patterns
- Generate analytics-ready summary tables for reporting
- Build a Power BI dashboard for business visualization
- Create a clean project structure suitable for portfolio and resume presentation

---

## Tech Stack

- **Programming Language:** Python
- **Libraries:** Pandas, NumPy
- **Database:** SQLite / MySQL
- **Query Language:** SQL
- **Visualization:** Power BI
- **Development Tools:** Jupyter Notebook, VS Code
- **Reporting:** Microsoft Word / Power BI
- **Version Control:** Git and GitHub

---

## Project Structure

```text
Vendor Performance/
│
├── data/                              # Raw and processed data files
├── log/                               # Pipeline execution logs
├── .ipynb_checkpoints/                # Jupyter temporary files
├── __pycache__/                       # Python cache files
│
├── begin_inventory.xlsx               # Inventory-related input data
├── vendor_sales_summary.xlsx          # Vendor sales summary output
├── ingestion_db.py                    # Data ingestion script
├── get_vendor_summary.py              # Vendor summary generation script
├── ingestion_db.txt                   # Notes or execution reference for ingestion
│
├── Exploratory Data Analysis.ipynb    # EDA notebook
├── Vendor_performance_Analysis.ipynb  # Vendor performance analysis notebook
│
├── inventory.db                       # Local database file
├── Vendor.pbix                        # Power BI dashboard file
├── Vendor_Performance_Report.docx     # Project report
│
├── requirements.txt                   # Python dependencies
├── .gitignore                         # Files excluded from Git tracking
└── README.md                          # Project documentation
