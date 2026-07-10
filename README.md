# Vendor Performance ETL and Analytics System

A data engineering and business analytics project focused on analyzing vendor performance, inventory movement, sales behavior, purchase contribution, profitability, and operational efficiency using Python, SQL, Pandas, relational databases, and Power BI.

This project demonstrates an end-to-end analytics workflow from raw business data ingestion to data transformation, SQL-based analysis, vendor summary generation, reporting, and dashboard visualization.

---

## Dashboard Preview

The project includes a Power BI dashboard that visualizes key vendor performance metrics such as total sales, total purchase, gross profit, profit margin, unsold capital, top vendors, top brands, and low-performing vendors.

![Vendor Performance Dashboard](assets/vendor-performance-dashboard.png)

---

## Project Overview

Vendor performance analysis is an important part of supply-chain and business operations. Businesses often work with multiple vendors, and it becomes necessary to evaluate vendor contribution, sales performance, inventory movement, purchase behavior, profit margin, and operational efficiency.

This project was developed to convert raw vendor, sales, purchase, and inventory data into structured analytical outputs. The workflow includes data ingestion, data cleaning, relational database handling, SQL-based analysis, vendor-level summary generation, exploratory data analysis, Power BI dashboard creation, and business reporting.

---

## Objectives

The main objectives of this project are:

- Build an end-to-end ETL pipeline for vendor, sales, purchase, and inventory data
- Clean, transform, validate, and load business data into a structured database
- Analyze vendor-wise sales, purchases, profitability, and inventory movement
- Identify top vendors, low-performing vendors, and low-performing brands
- Track profit margin, gross profit, purchase contribution, and unsold capital
- Generate analytics-ready summary outputs for reporting
- Build a Power BI dashboard for business visualization and decision-making
- Create a clean GitHub-ready project structure for portfolio and resume presentation

---

## Tech Stack

- Python
- Pandas
- NumPy
- SQL
- SQLite / MySQL
- Jupyter Notebook
- Power BI
- Excel
- Git and GitHub

---

## Project Structure

```text
Vendor Performance/
│
├── assets/
│   └── vendor-performance-dashboard.png
│
├── data/
│   └── Large raw data files are excluded from GitHub
│
├── begin_inventory.xlsx
├── vendor_sales_summary.xlsx
├── ingestion_db.py
├── get_vendor_summary.py
├── ingestion_db.txt
├── Exploratory Data Analysis.ipynb
├── Vendor_performance_Analysis.ipynb
├── Vendor.pbix
├── Vendor_Performance_Report.docx
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ETL Workflow

### 1. Data Ingestion

Raw business data related to vendors, sales, purchases, and inventory is loaded from CSV and Excel sources using Python and Pandas.

The ingestion process is handled through:

```text
ingestion_db.py
```

This script prepares the raw files for database loading and further analysis.

### 2. Data Cleaning

The raw data is checked and prepared for analysis. The cleaning process includes:

- Handling missing or inconsistent records
- Removing duplicate records where required
- Standardizing column formats
- Checking data quality issues
- Preparing data for relational storage and analysis

### 3. Data Transformation

The cleaned data is transformed into analysis-ready structures. This includes:

- Creating vendor-level summaries
- Preparing sales and purchase metrics
- Structuring inventory-related information
- Creating derived fields for analysis
- Preparing outputs for SQL analysis and Power BI dashboarding

### 4. Database Loading

The transformed data is loaded into a relational database using SQLite/MySQL. The database is used for structured querying, summary generation, and business analysis.

### 5. SQL-Based Analysis

SQL queries are used to analyze vendor performance across multiple business dimensions, including:

- Vendor-wise sales contribution
- Purchase contribution
- Inventory movement
- Delivery and operational variance
- Gross profit and profit margin
- Cost and revenue-related patterns
- Vendor comparison metrics

### 6. Vendor Summary Generation

The vendor summary generation process is handled using:

```text
get_vendor_summary.py
```

This script creates vendor-level summary outputs that can be used for reporting and dashboard visualization.

### 7. Dashboard Reporting

Power BI is used to build a dashboard from processed SQL and summary outputs. The dashboard provides a business-friendly view of vendor performance, profitability, sales contribution, purchase contribution, and operational efficiency.

---

## Power BI Dashboard Highlights

The dashboard includes the following key metrics and visualizations:

- Total Sales
- Total Purchase
- Gross Profit
- Profit Margin
- Unsold Capital
- Purchase Contribution Percentage
- Top Vendors by Sales
- Top Brands by Sales
- Low-Performing Vendors
- Low-Performing Brands
- Sales and Profit Margin Comparison

---

## Key Analysis Performed

This project includes the following analysis areas:

- Vendor-wise sales analysis
- Vendor purchase contribution analysis
- Inventory performance analysis
- Profitability and gross profit analysis
- Profit margin tracking
- Unsold capital analysis
- Top vendor and brand identification
- Low-performing vendor and brand identification
- Operational bottleneck identification
- Business reporting using processed SQL outputs

---

## Important Files

| File | Description |
|---|---|
| `ingestion_db.py` | Python script for data ingestion and database loading |
| `get_vendor_summary.py` | Python script for generating vendor-level summary outputs |
| `Exploratory Data Analysis.ipynb` | Notebook for initial dataset exploration and business understanding |
| `Vendor_performance_Analysis.ipynb` | Notebook for vendor performance analysis and insights |
| `Vendor.pbix` | Power BI dashboard file |
| `Vendor_Performance_Report.docx` | Project report document |
| `vendor_sales_summary.xlsx` | Vendor sales summary output used for reporting |
| `begin_inventory.xlsx` | Inventory-related data file |
| `assets/vendor-performance-dashboard.png` | Dashboard preview image used in README |

---

## Dataset Note

Large raw data files are excluded from this GitHub repository because they exceed GitHub file size limits.

Examples of excluded files:

```text
data/sales.csv
data/purchases.csv
inventory.db
```

The repository focuses on source code, notebooks, processed summary outputs, Power BI dashboard file, dashboard screenshot, and project documentation. Large raw datasets can be stored separately or handled using Git LFS if required.

---

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/anish2409/vendor-performance-etl-analytics.git
cd vendor-performance-etl-analytics
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run Data Ingestion

```bash
python ingestion_db.py
```

### 6. Generate Vendor Summary

```bash
python get_vendor_summary.py
```

### 7. Open Analysis Notebooks

```bash
jupyter notebook
```

Then open:

```text
Exploratory Data Analysis.ipynb
Vendor_performance_Analysis.ipynb
```

### 8. Open Power BI Dashboard

Open the following file using Microsoft Power BI Desktop:

```text
Vendor.pbix
```

---

## Business Impact

This project helps businesses understand vendor performance using structured data analysis and dashboard reporting.

It can support decision-making in areas such as:

- Identifying high-performing vendors
- Finding low-performing vendors and brands
- Monitoring sales and purchase contribution
- Tracking gross profit and profit margin
- Understanding inventory and unsold capital patterns
- Improving vendor comparison and reporting
- Supporting supply-chain and operational decision-making

---

## Skills Demonstrated

This project demonstrates practical skills in:

- Python programming
- Data cleaning and transformation
- ETL pipeline development
- SQL database handling
- Relational database design
- SQL querying and analysis
- Jupyter-based exploratory data analysis
- Power BI dashboard creation
- Business analytics and reporting
- Git and GitHub documentation

---

## Resume Highlight

Built an ETL and analytics system using Python, SQL, Pandas, SQLite/MySQL, and Power BI to clean, transform, validate, and analyze multi-vendor supply-chain data, enabling vendor comparison, profitability tracking, inventory analysis, cost trend monitoring, and dashboard-based business reporting.

---

## Author

**Anish Das**  
GitHub: [https://github.com/anish2409](https://github.com/anish2409)
