from extract import extract_parquet
from transform import clean_chunk
from load import load_to_postgres
import os

RAW_DATA_DIR = "../data/raw"
TABLE_NAME = "yellow_taxi_trips"
CONNECTION = "postgresql://postgres:Abdi1998@localhost:5432/nyc_taxi"

files = sorted(os.listdir(RAW_DATA_DIR))

for file in files:
    file_path = os.path.join(RAW_DATA_DIR, file)
    print(f"Processing file: {file_path}")

    for chunk in extract_parquet(file_path):
        clean_df = clean_chunk(chunk)
        load_to_postgres(clean_df, TABLE_NAME, CONNECTION)
        print(f"Loaded chunk of size: {len(clean_df)}")

print("ETL pipeline completed successfully.")
