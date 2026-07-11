"""
Data Cleaning Module for Favorita Kaggle Dataset
Production-ready preprocessing pipeline
"""

import pandas as pd
import numpy as np

def clean_sales_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and preprocess the main sales data."""
    df = df.copy()
    
    # Handle missing values
    df['sales'] = df['sales'].fillna(0)
    df['onpromotion'] = df['onpromotion'].fillna(0).astype(int)
    
    # Remove negative sales (data errors)
    df = df[df['sales'] >= 0]
    
    # Add basic time features
    df['date'] = pd.to_datetime(df['date'])
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df['day_of_week'] = df['date'].dt.dayofweek
    df['is_weekend'] = df['day_of_week'].isin([5, 6]).astype(int)
    
    return df

def aggregate_daily_sales(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate to daily level per store + family."""
    return df.groupby(['date', 'store_nbr', 'family']).agg({
        'sales': 'sum',
        'onpromotion': 'max',
        'year': 'first',
        'month': 'first',
        'day_of_week': 'first',
        'is_weekend': 'first'
    }).reset_index()