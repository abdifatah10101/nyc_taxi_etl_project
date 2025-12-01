title: "🚕 NYC Taxi ETL Pipeline (Python → Postgres → Looker Studio)"

description: >
  An end-to-end data engineering project that processes NYC Yellow Taxi trip data using Python ETL,
  PostgreSQL, SQL analytics, and Looker Studio visualizations. This pipeline demonstrates real-world 
  data engineering skills including raw data ingestion, chunk-based processing, data cleaning, 
  relational database loading, analytical modeling, and dashboard visualization.

architecture_overview:
  diagram: "png/architecture.png"
  summary: >
    The architecture shows the full flow from raw Parquet files to Python ETL, PostgreSQL ingestion,
    SQL analytics, and Looker Studio dashboarding.

project_structure: |
  nyc_taxi_etl_project/
  │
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
  │   └── raw/   (raw parquet files NOT stored in GitHub)
  │
  ├── sql/
  │   ├── create_table.sql
  │   ├── analytics_queries.sql
  │   └── daily_metrics.sql
  │
  ├── png/
  │   ├── architecture.png
  │   ├── dashboard.png
  │   └── dashboard_2.png
  │
  ├── requirements.txt
  └── README.md

technologies_used:
  extraction: ["Python", "Pandas", "PyArrow"]
  transformation: ["Python", "Pandas"]
  loading: ["SQLAlchemy", "PostgreSQL"]
  storage: "PostgreSQL"
  analytics: "SQL Aggregations"
  visualization: "Looker Studio"
  packaging: "requirements.txt"

etl_pipeline:
  extract:
    description: "Chunk-based extraction to avoid loading massive Parquet files into memory."
    code: |
      def extract_parquet(file_path, chunksize=500000):
          df = pd.read_parquet(file_path)
          for start in range(0, len(df), chunksize):
              yield df.iloc[start:start + chunksize]

  transform:
    description: >
      Transformation includes cleaning timestamps, filtering invalid rows, computing derived fields,
      and standardizing column names.
    code: |
      df = df.rename(columns={
          "VendorID": "vendor_id",
          "RatecodeID": "rate_code_id",
          "PULocationID": "pu_location_id",
          "DOLocationID": "do_location_id",
          "Airport_fee": "airport_fee"
      })

  load:
    description: "Loads cleaned chunks into PostgreSQL using SQLAlchemy."
    code: |
      df.to_sql(
          name=table_name,
          con=engine,
          if_exists='append',
          index=False,
          chunksize=50000,
          method='multi'
      )

analytics_layer:
  sql_query: |
    SELECT 
        DATE(tpep_pickup_datetime) AS trip_date,
        COUNT(*) AS total_trips,
        SUM(total_amount) AS total_revenue,
        AVG(trip_distance) AS avg_distance
    FROM yellow_taxi_trips
    GROUP BY trip_date
    ORDER BY trip_date;
  output_file: "analytics/combined_daily_metrics.csv"

dashboard:
  description: "Interactive Looker Studio dashboard displaying daily trends and KPIs."
  visuals:
    - "Daily Trip Volume"
    - "Daily Revenue"
    - "Average Trip Distance"
    - "KPI Summary"
  screenshots:
    - "png/dashboard.png"
    - "png/dashboard_2.png"

how_to_run:
  install_dependencies: "pip install -r requirements.txt"
  start_postgres: |
    CREATE DATABASE nyc_taxi;
  create_table: "Run sql/create_table.sql"
  run_etl: "python etl/run_etl.py"
  generate_analytics_csv: |
    Run sql/daily_metrics.sql and export results to analytics/combined_daily_metrics.csv
  build_dashboard: "Upload the analytics CSV into Looker Studio."

key_features:
  - "Chunk-based processing of large datasets"
  - "Clean modular ETL design"
  - "PostgreSQL relational modeling"
  - "SQL analytical modeling"
  - "Professional dashboard creation"
  - "Production-style project structure"

future_enhancements:
  - "Add dbt for transformation modeling"
  - "Move storage to AWS RDS or GCP CloudSQL"
  - "Add Airflow for scheduling"
  - "Create a Streamlit dashboard"
  - "Dockerize the ETL"

purpose: >
  This project demonstrates professional Data Engineering capabilities such as pipeline design,
  transformation logic, SQL modeling, cloud-ready architecture, dashboard visualization, and clean 
  portfolio-ready GitHub project structure.
