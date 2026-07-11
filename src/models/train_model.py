"""
Model Training Module
Production-ready XGBoost training pipeline for Favorita dataset
"""

import xgboost as xgb
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def train_xgboost(X_train, y_train, X_val=None, y_val=None):
    """Train XGBoost model with sensible defaults."""
    model = xgb.XGBRegressor(
        n_estimators=300,
        learning_rate=0.05,
        max_depth=8,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42,
        n_jobs=-1
    )
    model.fit(X_train, y_train)
    return model

def evaluate_model(model, X_test, y_test):
    """Evaluate model performance."""
    preds = model.predict(X_test)
    return {
        'MAE': mean_absolute_error(y_test, preds),
        'RMSE': mean_squared_error(y_test, preds, squared=False),
        'R2': r2_score(y_test, preds)
    }