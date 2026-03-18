import pandas as pd
import os

def load_sales_data(file_path):
    """Loads CSV data and performs basic validation."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Data file not found at {file_path}")
    
    df = pd.read_csv(file_path)
    print(f"Successfully loaded {df.shape[0]} rows and {df.shape[1]} columns.")
    return df
