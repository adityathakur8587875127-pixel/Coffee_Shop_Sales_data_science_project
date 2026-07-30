# Coffee_Shop_Sales_data_science_project
# ☕ Coffee Shop Sales Analysis & Revenue Forecasting

## 📌 Project Overview

This project is an end-to-end Data Science pipeline built using a real-world coffee shop sales dataset.

The dataset contains **149,116 transactions** collected over **6 months (January–June 2023)** from **three coffee shop locations in New York City**:

- Astoria
- Hell's Kitchen
- Lower Manhattan

The dataset contains **11 features**, including transaction date, transaction time, quantity sold, unit price, store information, and product details.

The objective of this project was to build a complete data science workflow—from **data cleaning and SQL analysis to exploratory data analysis, feature engineering, machine learning, and dashboard development**.

---

# 📂 Dataset Information

- **Rows:** 149,116
- **Time Period:** January 2023 – June 2023
- **Locations:** 3 Coffee Shops
- **Features:** 11

### Columns

- Transaction ID
- Transaction Date
- Transaction Time
- Transaction Quantity
- Store ID
- Store Location
- Product ID
- Unit Price
- Product Category
- Product Type
- Product Detail

---

# 🛠 Technologies Used

- Python
- Pandas
- NumPy
- SQLite
- SQL
- Plotly
- Dash
- Scikit-learn
- Matplotlib

---

# 🗄 SQL Analysis

The cleaned dataset was loaded into a SQLite database for analytical queries.

Some SQL tasks performed include:

- Revenue calculation
- Daily revenue by store
- GROUP BY analysis
- Aggregations
- HAVING clause
- JOIN operations
- Subqueries
- Views

Example business query:

> Calculate daily revenue for each coffee shop using **GROUP BY transaction date and store location**.

---

# 🧹 Data Cleaning

The dataset was thoroughly validated before analysis.

### ✔ Duplicate Check

- Verified duplicate Transaction IDs
- Confirmed transaction uniqueness

### ✔ Datetime Processing

The original dataset stored:

- Transaction Date
- Transaction Time

as separate columns.

These were combined into a single **Datetime** column to enable time-series analysis and feature engineering.

### ✔ Data Validation

Checked for:

- Missing values
- Invalid prices
- Invalid quantities
- Negative values
- Zero values

No invalid records were found.

### ✔ Outlier Analysis

High-price transactions (such as the **$45 Civet Cat Coffee**) were investigated and confirmed to be legitimate premium products rather than data errors.

---

# 📊 Exploratory Data Analysis (EDA)

Several business insights were extracted from the dataset.

### 📈 Revenue Trend

Revenue increased significantly over the six-month period.

Average daily revenue per store grew from approximately:

- **January:** ~$2,000–2,500/day
- **June:** ~$5,000–6,000/day

representing roughly **2–3× growth**.

---

### 📅 Day-of-Week Analysis

Contrary to common assumptions,

**weekday had very little effect on revenue.**

Sales remained relatively consistent from Monday through Sunday.

---

### ☕ Hourly Sales Pattern

Revenue peaked sharply during:

**8:00 AM – 10:00 AM**

After the morning rush, revenue stabilized throughout the afternoon.

---

# ⚙ Feature Engineering

Insights obtained during EDA were transformed into machine learning features.

### Calendar Features

- Day of Week
- Month
- Weekend Indicator

### Lag Features

- Revenue Lag (1 Day)
- Revenue Lag (7 Days)

### Rolling Features

- 7-Day Rolling Average Revenue
- 14-Day Rolling Average Revenue

Rows without sufficient historical information for lag and rolling calculations were removed instead of filling missing values with artificial zeros.

---

# 🤖 Machine Learning

The objective was to predict daily revenue.

## Baseline Model

A simple forecasting baseline was created using:

- 7-Day Rolling Average

Performance:

- **MAE ≈ $198**

---

## Random Forest Regressor

The Random Forest model slightly underperformed the baseline.

Performance:

- **MAE ≈ $207**

Possible reason:

- Overfitting caused by the relatively small training dataset (~400 observations after aggregation and train/test split).

---

## Linear Regression

Linear Regression produced the best results.

Performance:

- **MAE ≈ $185**

This represents approximately a **7% improvement** over the baseline model.

---

# 📈 Interactive Dashboard

An interactive dashboard was developed using **Dash + Plotly**.

### Dashboard Features

- Multi-select Store Filter
- Daily Revenue Trend
- Product Category Breakdown
- Hourly Revenue Pattern

All visualizations update dynamically based on the selected store(s).

---

# 💡 Key Business Insights

- Revenue increased approximately **2–3×** over six months.
- Morning hours (8–10 AM) generated the highest revenue.
- Weekend and weekday revenue patterns were surprisingly similar.
- Premium products (e.g., Civet Cat Coffee) were legitimate high-value sales.
- Linear Regression outperformed both the baseline and Random Forest models for revenue prediction.

---

# 🚀 Future Improvements

- Include weather data as an external feature.
- Add holiday and event information.
- Experiment with XGBoost and LightGBM.
- Deploy the dashboard to the cloud.
- Automate data updates with a scheduled pipeline.



---

# 📄 License

This project is intended for educational and portfolio purposes.
