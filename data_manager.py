import pandas as pd
from datetime import datetime

DATA_FILE = "mega_virada_data.csv"

def load_data(filepath=DATA_FILE):
    """Loads the Mega Sena data into a pandas DataFrame."""
    try:
        # The corrected CSV has a header: Ano,D1,D2,D3,D4,D5,D6
        df = pd.read_csv(filepath)
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

def preprocess_data(df):
    """Cleans and filters data for Mega da Virada."""
    if df is None:
        return None
    
    # The corrected CSV is ALREADY filtered for Mega da Virada (2009-2024)
    # We just need to ensure the 'Data' column exists for compatibility with analyzer.py
    # or update analyzer.py to use 'Ano' directly.
    # Let's create a dummy 'Data' column for compatibility, setting it to Dec 31st of that year.
    
    if 'Ano' in df.columns:
        df['Data'] = pd.to_datetime(df['Ano'].astype(str) + '-12-31')
        return df
    
    return df

def get_all_numbers(df):
    """Extracts all drawn numbers into a single list."""
    # Columns are named D1, D2, D3, D4, D5, D6
    number_cols = ['D1', 'D2', 'D3', 'D4', 'D5', 'D6']

    all_numbers = []
    for col in number_cols:
        if col in df.columns:
            all_numbers.extend(df[col].dropna().astype(int).tolist())
        
    return all_numbers
