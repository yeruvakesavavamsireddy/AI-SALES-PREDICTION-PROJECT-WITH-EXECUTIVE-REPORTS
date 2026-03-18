import pandas as pd

def clean_data(df):
    """Handles missing values and prepares time-series features."""
    df = df.copy()
    
    # Automatic Date Conversion
    date_col = next((col for col in df.columns if 'date' in col.lower()), None)
    if date_col:
        df[date_col] = pd.to_datetime(df[date_col])
        df['year'] = df[date_col].dt.year
        df['month'] = df[date_col].dt.month
        df['day'] = df[date_col].dt.day
        df = df.drop(columns=[date_col])

    # Handle Categorical variables (One-Hot Encoding)
    df = pd.get_dummies(df, drop_first=True)
    
    # Fill missing values
    df = df.fillna(df.median())
    
    return df