import logging

def ingest_db(df, table_name, conn):
    try:
        df.to_sql(
            table_name,
            conn,
            if_exists='replace',  # change to 'append' if needed
            index=False
        )
        logging.info(f"Data ingested successfully into {table_name}")
    except Exception as e:
        logging.error(f"Error ingesting data into {table_name}: {e}")
        raise
