# 🌿 Olist E-Commerce Analytics

An end-to-end e-commerce data analytics project using Python, MySQL, SQL, Power BI, and Streamlit to analyze Brazilian e-commerce data and discover meaningful business insights.

## 📌 Project Overview

This project analyzes the Brazilian Olist e-commerce dataset to understand sales performance, customer behavior, order delivery, payment methods, and product categories.

The project follows a complete data analytics workflow, from data cleaning to interactive dashboard development.

## 🎯 Project Objectives

- Analyze overall sales and order performance.
- Understand customer purchasing behavior.
- Analyze order status and delivery performance.
- Identify popular product categories.
- Analyze payment methods.
- Perform RFM customer segmentation.
- Study customer retention using cohort analysis.
- Build interactive dashboards for business insights.

## 🛠️ Technologies Used

- **Python:** Data cleaning and preprocessing
- **Pandas & NumPy:** Data manipulation
- **MySQL:** Database management
- **SQL:** Business analysis, RFM analysis, and cohort analysis
- **Power BI:** Interactive business intelligence dashboard
- **Streamlit:** Interactive web application
- **Plotly:** Interactive charts and visualizations
- **Jupyter Notebook:** Data exploration

## 📂 Project Structure

```text
olist-ecommerce-analytics/
│
├── data/
│   └── cleaned/
│
├── notebooks/
│   └── 01_load_and_clean.ipynb
│
├── sql/
│   └── SQL analysis files
│
├── app.py
├── olist_dashboard.pbix
├── README.md
└── requirements.txt
```

## 📁 Dataset Source

Dataset: Brazilian E-Commerce Public Dataset by Olist

Source: [Kaggle Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

The dataset contains approximately 100,000 orders from 2016–2018.

## 🧹 Data Cleaning – Python

- Loaded and explored the Olist dataset.
- Checked missing values and duplicates.
- Cleaned and prepared datasets for analysis.
- Processed geolocation data.
- Exported cleaned datasets for further analysis.

## 🗄️ SQL Analysis – MySQL

Performed business analysis using MySQL.

### Analysis Areas

1. Basic Business Analysis
2. Customer and Delivery Analysis
3. RFM Customer Segmentation
4. Cohort Retention Analysis

## 📊 Power BI Dashboard

Developed an interactive dashboard with:

- Total Revenue
- Total Orders
- Average Order Value
- Delivered Orders Percentage
- Monthly Revenue Trend
- Order Status Distribution
- Top Product Categories
- Top 5 Sellers
- Payment Method Analysis
- Customer Details

### Dashboard Preview



[olist e-commerce dashboard.pdf](https://github.com/user-attachments/files/35966276/olist.e-commerce.dashboard.pdf)
<img width="911" height="516" alt="Screenshot 2026-12-07 124852" src="https://github.com/user-attachments/assets/2eea1ebd-6a8d-4406-aab7-c8b5299d01a3" />

### Interactive Filters

- Purchase Month
- Customer State
- Product Category
- Order Status

### Interactive Filters Overview
<img width="1276" height="710" alt="Screenshot 2026-12-07 125724" src="https://github.com/user-attachments/assets/66c7abdf-03a1-4ac4-b82c-59488c0e6a3d" />


## 🌐 Streamlit Dashboard

Created an interactive web application using Streamlit and Plotly.

### Features

- Interactive slicers and filters
- Dynamic KPI cards
- Monthly revenue trend
- Order status analysis
- Payment method analysis
- Top product categories
- Top sellers
- Customer details table

## 📈 Key Project Findings

- Total Orders: **99,441**
- Delivered Orders: **96,478**
- Delivered Order Percentage: **97.02%**
- Canceled Orders: **625**

## 🚀 How to Run the Project

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd olist-ecommerce-analytics
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit Application

```bash
streamlit run app.py
```
### Streamlit Preview
<img width="1882" height="822" alt="Screenshot 2026-12-07 124257" src="https://github.com/user-attachments/assets/407cd731-62e9-41a1-8690-d9c9c9c5a298" />
<img width="1872" height="1001" alt="Screenshot 2026-12-07 124318" src="https://github.com/user-attachments/assets/fd30d861-26ea-424c-87ea-7149e6092f80" />




## 💡 Skills Demonstrated

- Data Cleaning and Preprocessing
- Exploratory Data Analysis
- SQL Querying
- Business Analytics
- Customer Segmentation
- Cohort Analysis
- Data Visualization
- Dashboard Development
- Interactive Application Development

## 👩‍💻 Author

**Varshitha**

B.Tech Student | Aspiring Data Analyst

[LinkedIn](https://www.linkedin.com/in/v-varshitha-a8809b327/) | [GitHub](https://github.com/Vanavoju-Varshitha7)
