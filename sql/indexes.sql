CREATE INDEX IF NOT EXISTS idx_pickup_time
    ON yellow_taxi_trips (tpep_pickup_datetime);

CREATE INDEX IF NOT EXISTS idx_dropoff_time
    ON yellow_taxi_trips (tpep_dropoff_datetime);

CREATE INDEX IF NOT EXISTS idx_trip_distance
    ON yellow_taxi_trips (trip_distance);

CREATE INDEX IF NOT EXISTS idx_fare_per_mile
    ON yellow_taxi_trips (fare_per_mile);
