import pandas as pd

def extract_data(csv_path):
    """Extract data from CSV file."""
    try:
        df = pd.read_csv(csv_path)
        print("Extraction successful.")
        return df
    except Exception as e:
        print("Error during extraction:", e)
        return None
