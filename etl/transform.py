import pandas as pd

def clean_chunk(df):
    # Rename columns to match Postgres (handles inconsistent cases)
    df = df.rename(columns={
        "VendorID": "vendor_id",
        "RatecodeID": "rate_code_id",
        "PULocationID": "pu_location_id",
        "DOLocationID": "do_location_id",
        "airport_fee": "airport_fee",
        "Airport_fee": "airport_fee"
    })

    # Drop rows with missing pickup or dropoff timestamps
    df = df.dropna(subset=['tpep_pickup_datetime', 'tpep_dropoff_datetime'])

    # Filter out invalid distances
    df = df[df['trip_distance'] > 0]

    # Convert datetime columns
    df['tpep_pickup_datetime'] = pd.to_datetime(df['tpep_pickup_datetime'])
    df['tpep_dropoff_datetime'] = pd.to_datetime(df['tpep_dropoff_datetime'])

    # Calculate trip duration in minutes
    df['trip_duration'] = (
        df['tpep_dropoff_datetime'] - df['tpep_pickup_datetime']
    ).dt.total_seconds() / 60

    # Avoid dividing by zero
    df['fare_per_mile'] = df['fare_amount'] / df['trip_distance'].replace(0, pd.NA)

    return df
