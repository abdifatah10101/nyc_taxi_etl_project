from sqlalchemy import create_engine

def load_to_postgres(df, table_name, connection_string):
    """
    Load a cleaned DataFrame into a Postgres table.

    Parameters:
    df (DataFrame): The cleaned chunk of data.
    table_name (str): Name of the target Postgres table.
    connection_string (str): SQLAlchemy-style connection URL.

    Returns:
    None
    """
    engine = create_engine(connection_string)

    df.to_sql(
        name=table_name,
        con=engine,
        if_exists='append',   # append new data
        index=False,          # do not write DF index to DB
        chunksize=50000,      # write in batches
        method='multi'        # faster multi-row insert
    )
