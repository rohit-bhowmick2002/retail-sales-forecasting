import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import xgboost as xgb
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import warnings
warnings.filterwarnings('ignore')

print("Loading real Kaggle Favorita dataset...")

# Load main training data (user should place train.csv in data/raw/)
df = pd.read_csv('/home/user/retail_forecasting/data/raw/train.csv', parse_dates=['date'])

# Optional: Load additional files
try:
    stores = pd.read_csv('/home/user/retail_forecasting/data/raw/stores.csv')
    holidays = pd.read_csv('/home/user/retail_forecasting/data/raw/holidays_events.csv', parse_dates=['date'])
    oil = pd.read_csv('/home/user/retail_forecasting/data/raw/oil.csv', parse_dates=['date'])
except:
    print("Additional files not found. Proceeding with basic features.")

print(f"Dataset loaded: {len(df):,} rows")

# Feature Engineering
df['month'] = df['date'].dt.month
df['year'] = df['date'].dt.year
df['day_of_week'] = df['date'].dt.dayofweek
df['is_weekend'] = df['day_of_week'].isin([5, 6]).astype(int)

# Aggregate daily sales per store + family (category)
daily_sales = df.groupby(['date', 'store_nbr', 'family']).agg({
    'sales': 'sum',
    'onpromotion': 'max',
    'month': 'first',
    'year': 'first',
    'day_of_week': 'first',
    'is_weekend': 'first'
}).reset_index()

print(f"Daily aggregated records: {len(daily_sales):,}")

# Train/Test split (last 6 months as test)
train = daily_sales[daily_sales['date'] < '2017-08-01']
test = daily_sales[daily_sales['date'] >= '2017-08-01']

features = ['month', 'year', 'day_of_week', 'is_weekend', 'onpromotion']
X_train, X_test = train[features], test[features]
y_train, y_test = train['sales'], test['sales']

# XGBoost Model
print("Training XGBoost model on real data...")
xgb_model = xgb.XGBRegressor(
    n_estimators=300,
    learning_rate=0.05,
    max_depth=8,
    random_state=42,
    n_jobs=-1
)
xgb_model.fit(X_train, y_train)

preds = xgb_model.predict(X_test)

mae = mean_absolute_error(y_test, preds)
rmse = np.sqrt(mean_squared_error(y_test, preds))
r2 = r2_score(y_test, preds)

print(f"\n=== Real Kaggle Dataset Results ===")
print(f"MAE : {mae:,.2f}")
print(f"RMSE: {rmse:,.2f}")
print(f"R²  : {r2:.4f}")

# Save results
results = pd.DataFrame({
    'model': ['XGBoost'],
    'MAE': [mae],
    'RMSE': [rmse],
    'R2': [r2]
})
results.to_csv('/home/user/retail_forecasting/reports/kaggle_model_results.csv', index=False)

# Visualizations
plt.style.use('seaborn-v0_8')
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Sales Trend
daily_sales.groupby('date')['sales'].sum().plot(ax=axes[0,0], title='Daily Total Sales Trend')
axes[0,0].set_ylabel('Sales')

# Sales by Family (Category)
daily_sales.groupby('family')['sales'].sum().sort_values(ascending=False).head(10).plot(
    kind='bar', ax=axes[0,1], title='Top 10 Product Families by Sales')
axes[0,1].tick_params(axis='x', rotation=45)

# Actual vs Predicted
axes[1,0].scatter(y_test, preds, alpha=0.3)
axes[1,0].plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--')
axes[1,0].set_title('XGBoost: Actual vs Predicted')
axes[1,0].set_xlabel('Actual Sales')
axes[1,0].set_ylabel('Predicted Sales')

# Feature Importance
importances = pd.Series(xgb_model.feature_importances_, index=features).sort_values()
importances.plot(kind='barh', ax=axes[1,1], title='Feature Importance (XGBoost)')

plt.tight_layout()
plt.savefig('/home/user/retail_forecasting/images/kaggle_eda_results.png', dpi=150, bbox_inches='tight')

print("\n✅ Kaggle version project completed successfully!")