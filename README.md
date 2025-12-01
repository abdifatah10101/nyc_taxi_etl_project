# 🚕 NYC Taxi ETL Pipeline (Python → PostgreSQL → Looker Studio)
![Python](https://img.shields.io/badge/Python-3.13-blue.svg)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-18-blue)
![Looker](https://img.shields.io/badge/Looker--Studio-blue)
![ETL](https://img.shields.io/badge/Pipeline-ETL-yellow)

## 🚀 Project Highlights

  - "Complete ETL pipeline built from scratch using NYC Taxi trip data"
  - "Processes millions of rows via chunked Parquet extraction"
  - "Transforms and cleans data for analytics use"
  - "Loads structured data into PostgreSQL using SQLAlchemy"
  - "Creates daily analytical metrics using SQL"
  - "Visualized insights using Looker Studio dashboard"
  - "Follows industry-standard Data Engineering folder structure"

## 1. Project Overview

  This project demonstrates an end-to-end Data Engineering workflow:
  extracting large Parquet files, cleaning + transforming the data,
  loading it into PostgreSQL, generating analytical datasets, and visualizing
  the results in Looker Studio. The NYC Yellow Taxi dataset contains millions
  of transportation records, making it an ideal real-world scenario.

## 2. Tech Stack
- **Python 3.13** — Core language for running the ETL pipeline
- **Pandas** — Used for DataFrame manipulation, cleaning, and feature engineering
- **PyArrow** — Enables fast reading of large Parquet files
- **SQLAlchemy** — Handles efficient batch inserts into PostgreSQL
- **PostgreSQL 18** — Stores the cleaned analytical taxi dataset
- **pgAdmin / psql** — Tools used for database management and running SQL queries
- **Looker Studio** — Used to build interactive dashboards and daily metrics visualizations
- **Git & GitHub** — Version control, documentation, and project tracking
- **Virtual Environment (venv)** — Keeps dependencies isolated and consistent

## 3. Project Architecture
```bash
  folder_structure: |
    nyc_taxi_etl_project/
    ├── etl/
    │   ├── extract.py
    │   ├── transform.py
    │   ├── load.py
    │   └── run_etl.py
    │
    ├── analytics/
    │   └── combined_daily_metrics.csv
    │
    ├── data/
    │   └── raw/     # Parquet files NOT stored in GitHub
    │
    ├── sql/
    │   ├── create_table.sql
    │   ├── daily_metrics.sql
    │   └── analytics_queries.sql
    │
    ├── png/
    │   ├── architecture.png
    │   ├── dashboard.png
    │   └── dashboard_2.png
    │
    ├── requirements.txt
    └── README.md
```

## 4. Step-by-Step ETL Process

### 4.1 Extract 

      Extracts large Parquet files in 500k-row chunks to prevent memory exhaustion.
    code: |
      def extract_parquet(file_path, chunksize=500000):
          df = pd.read_parquet(file_path)
          for start in range(0, len(df), chunksize):
              yield df.iloc[start:start + chunksize]

### 4.2 Transform

      Cleans data, transforms timestamps, removes invalid rows, and engineers new features
      such as trip_duration and fare_per_mile.
    code: |
      df = df.rename(columns={
          "VendorID": "vendor_id",
          "RatecodeID": "rate_code_id",
          "PULocationID": "pu_location_id",
          "DOLocationID": "do_location_id",
          "Airport_fee": "airport_fee"
      })

### 4.3 Load

      Loads processed chunks into PostgreSQL using SQLAlchemy with batch inserts.
    code: |
      df.to_sql(
          name=table_name,
          con=engine,
          if_exists='append',
          index=False,
          chunksize=50000,
          method='multi'
      )

## 5. Database Schema

  table: "yellow_taxi_trips"
  columns:
    vendor_id: "INT"
    tpep_pickup_datetime: "TIMESTAMP"
    tpep_dropoff_datetime: "TIMESTAMP"
    passenger_count: "INT"
    trip_distance: "FLOAT"
    rate_code_id: "INT"
    pu_location_id: "INT"
    do_location_id: "INT"
    payment_type: "INT"
    fare_amount: "NUMERIC"
    trip_duration: "FLOAT"
    fare_per_mile: "FLOAT"
  definition_file: "sql/create_table.sql"

## 6. SQL Queries Included

    Daily metrics are extracted via SQL to create a ready-to-visualize dataset.
  sql_query: |
    SELECT 
        DATE(tpep_pickup_datetime) AS trip_date,
        COUNT(*) AS total_trips,
        SUM(total_amount) AS total_revenue,
        AVG(trip_distance) AS avg_distance
    FROM yellow_taxi_trips
    GROUP BY trip_date
    ORDER BY trip_date;
  output: "analytics/combined_daily_metrics.csv"

## 7. Dashboard:

  tool: "Looker Studio"
  visuals:
    - "Daily Trip Volume"
    - "Daily Revenue"
    - "Average Trip Distance"
    - "KPI Summary Cards"
  screenshots:
    - "png/dashboard.png"
    - "png/dashboard_2.png"

## 8. How To Run:

  install_dependencies: "pip install -r requirements.txt"

  create_postgres_database: |
    CREATE DATABASE nyc_taxi;

  create_table: "Run: sql/create_table.sql"

  run_etl: |
    python etl/run_etl.py

  generate_analytics_csv: |
    Run: sql/daily_metrics.sql
    Save results → analytics/combined_daily_metrics.csv

  build_dashboard: |
    Import analytics CSV into Looker Studio and design visuals.

## 9. Future Improvements:
  - "Implement dbt for transformations"
  - "Migrate database to AWS RDS or GCP CloudSQL"
  - "Use Airflow to schedule ETL"
  - "Add Great Expectations for data validation"
  - "Build Streamlit dashboard"
  - "Dockerize the ETL for deployment"

## 10. Purpose:
  This project showcases real-world Data Engineering skills: efficient ingestion of large datasets,
  transformation logic, PostgreSQL modeling, SQL analytical workflows, dashboard creation, and
  clean, production-style GitHub organization. Ideal for portfolios and interviews.
