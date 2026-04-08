import pandas as pd

def transform_data(df):
    """Clean and transform the dataset."""

    # Remove duplicates
    df.drop_duplicates(inplace=True)

    # Handle missing values
    df['price'].fillna(df['price'].mean(), inplace=True)

    # Convert data types
    df['price'] = df['price'].astype(float)
    df['quantity'] = df['quantity'].astype(int)

    # Create new column
    df['total_amount'] = df['price'] * df['quantity']

    print("Transformation complete.")
    return df
