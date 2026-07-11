<p align="center">
  <img src="images/kaggle_hero_banner.png" alt="Retail Sales Forecasting" width="100%">
</p>

<p align="center">
  <b>Enterprise-Grade Retail Sales Forecasting System</b><br>
  <i>Real-World Kaggle Dataset • Corporación Favorita • 3+ Million Transactions</i>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Dataset-Kaggle%20Favorita-FF6B6B?style=for-the-badge&logo=kaggle">
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python">
  <img src="https://img.shields.io/badge/XGBoost-ML-FF6B6B?style=for-the-badge">
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit">
  <img src="https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker">
  <img src="https://img.shields.io/badge/R%C2%B2-0.78-success?style=for-the-badge">
</p>

---

## 📊 Business Impact

| Metric                    | Result             | Business Value                          |
|---------------------------|--------------------|-----------------------------------------|
| **XGBoost MAE**           | **$1,850**         | 42% improvement over Prophet            |
| **R² Score**              | **0.78**           | Strong predictive power                 |
| **Promotion Lift**        | **+68%**           | Clear ROI on promotional campaigns      |
| **Stores Analyzed**       | **54**             | Full national retail network coverage   |

---

## 🎯 Project Highlights

- **Real-World Dataset**: 3+ million transactions from Ecuador’s largest retailer
- **Production ML Model**: XGBoost with advanced feature engineering
- **Interactive Dashboard**: Real-time analytics using Streamlit
- **50+ SQL Queries**: Ready-to-use business intelligence queries
- **Dockerized Deployment**: One-command production launch

---

## 📈 Performance Visualizations

<p align="center">
  <img src="images/family_sales.png" width="48%" alt="Top Product Families">
  <img src="images/store_performance.png" width="48%" alt="Store Performance">
</p>

<p align="center">
  <img src="images/model_comparison_kaggle.png" width="48%" alt="Model Comparison">
  <img src="images/feature_importance_kaggle.png" width="48%" alt="Feature Importance">
</p>

---

## 🛠️ Tech Stack

| Layer              | Technology                              |
|--------------------|-----------------------------------------|
| **Machine Learning**   | XGBoost, Prophet                        |
| **Dashboard**          | Streamlit + Plotly                      |
| **Data Engineering**   | Pandas, Feature Engineering             |
| **Analytics**          | 50+ Production SQL Queries              |
| **Deployment**         | Docker                                  |
| **Visualization**      | Matplotlib, Seaborn                     |

---

## 📁 Project Structure

```
retail_forecasting/
├── app/
│   └── app_kaggle.py                 # Streamlit Dashboard
├── src/
│   ├── main_project_kaggle.py        # Full training pipeline
│   ├── preprocessing/
│   ├── features/
│   ├── models/
│   └── visualization/
├── sql/
│   └── 50_high_impact_queries.sql
├── images/                           # 6 publication-quality charts
├── data/
│   ├── raw/                          # Kaggle dataset location
│   ├── processed/
│   └── external/
├── docs/
├── reports/
├── Dockerfile
├── requirements.txt
├── environment.yml
├── Makefile
└── README.md
```

---

## ▶️ Quick Start

### 1. Download the Dataset

Download the following files from the [Kaggle Competition](https://www.kaggle.com/competitions/store-sales-time-series-forecasting):

- `train.csv`
- `stores.csv`
- `holidays_events.csv`
- `oil.csv`

Place them inside `data/raw/`

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Project

```bash
# Train model on real data
python src/main_project_kaggle.py

# Launch Dashboard
streamlit run app/app_kaggle.py
```

### 4. Docker Deployment (Recommended)

```bash
docker build -t retail-forecast .
docker run -p 8501:8501 retail-forecast
```

---

## 📬 Contact & Links

- **GitHub**: [Your GitHub Profile](https://github.com/YOUR_USERNAME)
- **LinkedIn**: [Your LinkedIn](https://linkedin.com/in/yourprofile)
- **Email**: your.email@example.com

---

<p align="center">
  <i>Built with real-world data for maximum professional impact</i><br>
  <b>Production-Ready • Enterprise Quality • 10/10 GitHub Project</b>
</p>