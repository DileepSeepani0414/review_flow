# 📊 Customer Review Analysis Pipeline (Forms → SQL Server → Power BI)

## 📖 Overview

This project demonstrates an **end-to-end data pipeline** for collecting, storing, and analyzing customer reviews using **Python, MS SQL Server, and Power BI**.

The dataset is a **combination of real user responses collected via forms and synthetic reviews generated using ChatGPT**, enabling realistic as well as scalable data analysis.

The project simulates a **real-world data engineering and business intelligence workflow**, covering ETL, database design, and reporting.

---

## 🏗️ Architecture

```
Forms / Generated Data
        ↓
Python Scripts (ETL)
        ↓
MS SQL Server (Database + Tables)
        ↓
Power BI (Dashboard - WIP)
```

---

## 📂 Project Structure

```
├── 1.Dataset/
│   └── Raw and processed review data files
│
├── 2.SQL Database Code/
│   └── SQL scripts for:
│       - Database creation
│       - Table creation
│
├── 3.Python_Code/
│   ├── CSV to DB.py
│   │   └── Loads data from CSV/forms into SQL Server
│   └── Auto Scheduler_Code.py
│       └── Automates data upload process
│
├── 4.Power BI/
│   └── Power BI report file (Work in Progress)
```

---

## ⚙️ Technologies Used

* **Python**

  * pandas
  * pyodbc

* **MS SQL Server**

  * Database creation
  * Table design
  * Data storage

* **Power BI**

  * Data visualization
  * Dashboard development

---

## 🔄 Data Pipeline

### 1. Data Collection

* Reviews are collected from:

  * Forms (real user input)
  * ChatGPT-generated data

### 2. Data Ingestion (Python ETL)

* Reads CSV/form data
* Cleans and transforms data
* Loads data into SQL Server

### 3. Database (SQL Server)

* Stores structured review data
* Enables querying and analysis

### 4. Reporting (Power BI)

* Connects to SQL Server
* Builds dashboards and insights *(currently WIP)*

---

## 🚀 Features

* Automated data ingestion using Python
* Structured relational database design
* End-to-end ETL pipeline
* Integration with Power BI
* Combination of real and synthetic data

---

## 📊 Current Status

🚧 **Power BI Dashboard is Work in Progress**

* Data pipeline completed
* Database integration done
* Dashboard development ongoing

