# 🛒 Olist E-Commerce Analytics Dashboard

> **End-to-end data analytics project** — transforming 100,000+ Brazilian e-commerce orders into actionable business insights, built with Python, SQL, and Streamlit.

[![Live Demo](https://img.shields.io/badge/🚀%20Live%20Demo-Streamlit%20Cloud-FF4B4B?style=for-the-badge)](https://olist-ecommerce-analytics-portfolio-project.streamlit.app)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://sqlite.org)
[![Plotly](https://img.shields.io/badge/Plotly-Charts-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com)

---

## 📸 Screenshots

### 🏠 Landing Page — Dashboard Overview
![Landing Page with sidebar navigation](screenshots/02_landing_page.png)

### 🗂️ Analysis Modules — Feature Cards
![Six analysis feature cards](screenshots/01_feature_cards.png)

### 📅 Weekday vs Weekend Orders
![Weekday vs Weekend analysis page](screenshots/03_weekday_vs_weekend.png)

### ⭐ Review & Payment Analysis
![Review and Payment analysis page](screenshots/05_review_payment.png)

### 📦 Delivery Speed & Customer Satisfaction
![Delivery Analysis page](screenshots/04_delivery_analysis.png)

---

## 🎯 Project Overview

This project performs a **full end-to-end data analytics pipeline** on the [Olist Brazilian E-Commerce dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) from Kaggle. The pipeline covers:

1. **Extract** — Load raw CSV data from Kaggle
2. **Transform** — Clean, join, and aggregate data with Pandas
3. **Load** — Store processed data in an SQLite database
4. **Visualise** — Serve interactive charts via a multi-page Streamlit dashboard

The dashboard answers **6 key business questions** about the Olist marketplace:

| # | Analysis | Key Question |
|---|---|---|
| 1 | Weekday vs Weekend | When do customers shop most? |
| 2 | Review & Payment | Do 5-star reviews correlate with credit card spend? |
| 3 | Delivery Analysis | Does faster delivery lead to better review scores? |
| 4 | São Paulo Market | How does Brazil's biggest city compare in pricing? |
| 5 | Revenue Trends | How did revenue grow from 2016 to 2018? |
| 6 | Top Categories | Which product categories drive the most revenue? |

---

## 📊 Key Metrics

| Metric | Value |
|---|---|
| Total Orders Analysed | **99,441** |
| Total Revenue (BRL) | **R$ 16.0 Million** |
| Unique Customers | **99,441** |
| Active Sellers | **3,095** |
| Time Period | **2016 – 2018** |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Language** | Python 3.11 |
| **ETL Pipeline** | Pandas, SQLAlchemy |
| **Database** | SQLite |
| **Dashboard** | Streamlit 1.35 |
| **Charts** | Plotly Express |
| **Deployment** | Streamlit Community Cloud |

---

## 📁 Project Structure

```
olist-ecommerce-analytics/
│
├── 📂 Apps/                        # Streamlit app (entry point for deployment)
│   ├── app.py                      # Landing page & navigation hub
│   ├── .streamlit/
│   │   └── config.toml             # Dark theme configuration
│   └── pages/                      # Multi-page analysis modules
│       ├── 1_Weekday_vs_Weekend.py
│       ├── 2_Review_and_Payment.py
│       ├── 3_Delivery_Analysis.py
│       ├── 4_Sao_Paulo_Market.py
│       ├── 5_Revenue_Trends.py
│       └── 6_Top_Categories.py
│
├── 📂 Python ETL/                  # Data pipeline scripts
│   ├── Extract.py                  # Load CSVs from Kaggle
│   ├── Transform.py                # Clean & join data with Pandas
│   ├── Load.py                     # Write to SQLite database
│   └── run_etl.py                  # Orchestration — run full pipeline
│
├── 📂 screenshots/                 # Dashboard screenshots for README
│
├── ecommerce.db                    # SQLite database (slim, production-ready)
├── requirements.txt                # Python dependencies
├── runtime.txt                     # Python version pin for Streamlit Cloud
└── README.md
```

---

## 🚀 Live Demo

The app is deployed on **Streamlit Community Cloud** and accessible here:

> **🌐 [https://olist-ecommerce-analytics-portfolio-project.streamlit.app](https://olist-ecommerce-analytics-portfolio-project.streamlit.app)**

---

## 💻 Run Locally

### Prerequisites
- Python 3.11+
- Git

### Setup

```bash
# 1. Clone the repository
git clone https://github.com/krishnaprasadc-1810/olist-ecommerce-analytics.git
cd olist-ecommerce-analytics

# 2. Create a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the dashboard
streamlit run Apps/app.py
```

The app will open at **http://localhost:8501**

---

## 🔄 ETL Pipeline

To re-run the full data pipeline (requires original Kaggle CSVs):

```bash
# Place Kaggle CSV files in the data/ directory, then:
cd "Python ETL"
python run_etl.py
```

**Pipeline Steps:**

```
Extract.py  →  Raw CSVs from Kaggle
     ↓
Transform.py →  Clean, join, aggregate with Pandas
     ↓
Load.py      →  Write tables to SQLite (ecommerce.db)
     ↓
Streamlit    →  Query DB and render charts
```

---

## 📈 Analysis Pages

### 1. 📅 Weekday vs Weekend Orders
Compares order volumes and revenue split between weekdays and weekends. Reveals that **77.3% of orders** are placed on weekdays.

### 2. ⭐ Review & Payment Analysis
Explores the relationship between 5-star customer reviews and credit card payment behaviour. **44,333 orders** achieved 5-star ratings with credit card — average spend of **R$ 159.16**.

### 3. 📦 Delivery Speed & Customer Satisfaction
Analyses how transit time directly impacts review scores. Shows that orders with the **lowest review scores (1-star) have the longest average delivery times (30+ days)**.

### 4. 🏙️ São Paulo Market
Deep-dives into Brazil's biggest e-commerce city — comparing pricing and payment patterns against the national average.

### 5. 📈 Revenue Trends
Month-over-month revenue and order volume growth from 2016 to 2018, showing Olist's rapid growth trajectory.

### 6. 🏆 Top Categories
Ranks product categories by total revenue — identifying which categories drive the most business value.

---

## 📦 Dataset

- **Source:** [Olist Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) on Kaggle
- **Size:** 100,000+ orders across 9 relational tables
- **Period:** September 2016 – October 2018
- **License:** CC BY-NC-SA 4.0

---

## 🧰 Dependencies

```
pandas==2.2.2
sqlalchemy==2.0.30
streamlit==1.35.0
plotly==5.22.0
python-dotenv==1.0.1
```

---

## 👤 Author

**Krishna Prasad C**
- GitHub: [@krishnaprasadc-1810](https://github.com/krishnaprasadc-1810)

---

## ⭐ Show Your Support

If you found this project useful or interesting, please consider giving it a ⭐ on GitHub!

---

*Built as a data analytics portfolio project demonstrating end-to-end pipeline design, SQL data modelling, and interactive dashboard development.*
