import pandas as pd

def extract_parquet(file_path, chunksize=500000):
    df = pd.read_parquet(file_path)

    # Yield the DataFrame in chunks
    for start in range(0, len(df), chunksize):
        yield df.iloc[start:start + chunksize]
