from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_to_sqlite

def run_pipeline():
    print("Starting ETL Pipeline...\n")

    # Extract
    df = extract_data("data/sales.csv")

    if df is not None:
        # Transform
        df_transformed = transform_data(df)

        # Load
        load_to_sqlite(df_transformed)

    print("\nETL Pipeline Completed.")

if __name__ == "__main__":
    run_pipeline()
