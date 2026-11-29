
# Automated CRM ETL Pipeline

## Project Overview

An automated ETL (Extract, Transform, Load) pipeline designed to process, validate, clean, and transform CRM data into structured, analytics-ready datasets.

The project simulates real-world CRM data engineering scenarios, including duplicate records, missing values, inconsistent formatting, invalid data types, and business rule violations.

It follows the Medallion Architecture approach to separate raw, cleaned, and business-ready data.

**Project Status: In Development**

## Tech Stack

### Current Technologies

- Python
- Pandas
- NumPy (via Pandas)
- Git and GitHub
- Visual Studio Code
- CSV

### Planned Integrations

- PostgreSQL
- SQL
- Apache Airflow
- Microsoft Power BI

## Data Architecture

The pipeline follows a three-layer architecture:

| Layer | Purpose |
|-------|---------|
| Bronze | Raw CRM data extraction and preservation |
| Silver | Data cleaning, standardization, validation, and transformation |
| Gold | Business-ready datasets, aggregations, and reporting |

### Pipeline Workflow

Raw CRM Data (CSV)
        |
        v
Data Extraction
        |
        v
Data Profiling and Validation
        |
        v
Data Quality Reporting
        |
        v
Data Cleaning and Transformation
        |
        v
Silver Layer / Rejected Records
        |
        v
Gold Layer
        |
        v
PostgreSQL
        |
        v
Power BI Dashboards

## Key Features

### Data Extraction and Profiling

- CSV data ingestion using Pandas
- Dataset structure and schema inspection
- Statistical summaries
- Data type identification
- Missing value analysis

### Data Validation

- Missing value detection
- Duplicate record detection
- Case-insensitive company name validation
- Invalid numeric value detection
- Negative revenue detection
- Date format validation
- Industry classification validation
- Business rule validation

### Data Transformation (In Progress)

- Text normalization and standardization
- Numeric and datetime conversion
- Duplicate record removal
- Missing value handling
- Invalid record quarantine
- Cleaned dataset generation

### Data Quality Reporting

- Automated validation summaries
- Dictionary-to-DataFrame conversion
- CSV-based data quality reports
- Reusable validation metrics

### Planned Features

- PostgreSQL database integration
- Automated pipeline orchestration
- Historical data quality monitoring
- Business intelligence dashboards
- Logging and exception handling
- Automated pipeline testing

## Project Structure

    automated-crm-etl-pipeline/
    |
    |-- data/
    |   |-- raw/
    |   |   |-- companies.csv
    |   |-- processed/
    |   |-- rejected/
    |
    |-- logs/
    |
    |-- reports/
    |   |-- data_quality_report.csv
    |
    |-- src/
    |   |-- __init__.py
    |   |-- extract.py
    |   |-- transform.py
    |   |-- validate.py
    |   |-- load.py
    |
    |-- .env.example
    |-- .gitignore
    |-- main.py
    |-- requirements.txt
    |-- README.md

## Sample Data Quality Results

The pipeline processes a synthetic CRM dataset containing intentional data quality issues.

| Validation Metric | Detected Count |
|-------------------|---------------:|
| Total Records | 10 |
| Missing Company Names | 1 |
| Missing Revenue Values | 1 |
| Normalized Duplicate Company Names | 1 |
| Invalid Revenue Values | 1 |
| Negative Revenue Values | 1 |
| Invalid Date Values | 0 |
| Invalid Industry Values | 0 |

The duplicate and invalid revenue metrics have been implemented as validation checks and are pending inclusion in the exported summary report.

## Installation and Setup

### 1. Create a Virtual Environment

    python -m venv .venv

### 2. Activate the Virtual Environment

Windows PowerShell:

    .\.venv\Scripts\Activate.ps1

### 3. Install Dependencies

    pip install -r requirements.txt

### 4. Run Data Extraction and Validation

From the project root directory:

    python src/extract.py

### 5. Run Data Transformation

    python src/transform.py

### 6. View Data Quality Report

The generated report is available at:

    reports/data_quality_report.csv

## Project Roadmap

- [x] Project environment and folder structure
- [x] Raw data extraction
- [x] Data profiling
- [x] Data validation checks
- [x] Automated CSV quality report export
- [ ] Complete data quality report metrics
- [ ] Silver Layer transformation
- [ ] Rejected record management
- [ ] Gold Layer aggregation
- [ ] PostgreSQL integration
- [ ] Pipeline orchestration
- [ ] Power BI dashboards
- [ ] Automated testing and optimization

## Skills Demonstrated

- Data Engineering
- ETL Pipeline Development
- Python Programming
- Pandas Data Processing
- Data Profiling
- Data Quality Management
- Data Validation
- CRM Data Management
- Medallion Architecture Design
- Version Control

## Business Use Case

This project demonstrates how raw CRM data can be processed into reliable and standardized datasets to support business intelligence, operational reporting, and data-driven decision-making.

The pipeline is designed to simulate common data engineering challenges encountered in enterprise CRM and business intelligence environments.

## Data Privacy

All sample records used in this project are synthetic and intended for educational and portfolio demonstration purposes.
