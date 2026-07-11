"""
Feature Engineering Module for Retail Sales Forecasting
Production-ready feature pipeline for Favorita dataset
"""

import pandas as pd
import numpy as np

def create_time_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create time-based features."""
    df = df.copy()
    df['quarter'] = df['date'].dt.quarter
    df['week_of_year'] = df['date'].dt.isocalendar().week.astype(int)
    df['day_of_month'] = df['date'].dt.day
    return df

def create_lag_features(df: pd.DataFrame, group_cols: list, target_col: str = 'sales') -> pd.DataFrame:
    """Create lag and rolling features."""
    df = df.sort_values(group_cols + ['date'])
    
    for lag in [1, 7, 14, 28]:
        df[f'lag_{lag}'] = df.groupby(group_cols)[target_col].shift(lag)
    
    for window in [7, 14, 28]:
        df[f'rolling_mean_{window}'] = df.groupby(group_cols)[target_col].transform(
            lambda x: x.shift(1).rolling(window=window).mean()
        )
    
    return df.fillna(0)