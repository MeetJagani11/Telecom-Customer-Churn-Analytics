# 📡 Telecom Customer Churn & Retention Analytics

<p align="center">

  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white" />
  <img src="https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />

</p>

<p align="center">
  <b>📊 Turning Customer Data into Retention Strategies</b>
</p>

---

## 📌 Project Overview

This project focuses on analyzing telecom customer churn behavior to identify the key factors associated with customer attrition.

Using **SQL, Python, and Power BI**, I performed data cleaning, exploratory data analysis, business-focused SQL queries, and interactive dashboard development to discover customer retention opportunities.

🎯 **Objective:** Understand why customers leave and identify high-risk customer segments to support data-driven business decisions.

---

## 📊 Dashboard Preview

![Telecom Customer Churn Dashboard](Dashboard_Screenshot.PNG)

---

## 📁 Dataset Details

| Attribute | Details |
|---|---|
| Total Records | 100,000 |
| Total Columns | 19 |
| Unique Customers | 100,000 |
| Target Variable | `churn` |
| Dataset Type | Synthetic Practice Dataset |

**Key Features:**
- Customer ID and Signup Date
- Region and Contract Type
- Internet Service and Payment Method
- Tenure and Monthly Charges
- Support Tickets and Late Payments
- Customer Churn and Churn Reason

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|---|---|
| 🐬 MySQL | Data querying and business analysis |
| 🐍 Python | Data cleaning, analysis and visualization |
| 🐼 Pandas | Data manipulation |
| 🔢 NumPy | Numerical operations |
| 📈 Matplotlib | Data visualization |
| 🎨 Seaborn | Statistical visualizations |
| 📊 Power BI | Interactive dashboard |
| 📗 Excel / CSV | Dataset preparation |

---

## 🔍 Key Business Insights

### 1️⃣ Overall Customer Churn

| KPI | Result |
|---|---:|
| Total Customers | 100,000 |
| Churned Customers | 30,873 |
| Retained Customers | 69,127 |
| Overall Churn Rate | **30.87%** |

### 2️⃣ Contract-wise Churn Analysis

| Contract Type | Churn Rate |
|---|---:|
| Month-to-month | 🔴 39.74% |
| One year | 🟡 19.79% |
| Two year | 🟢 19.25% |

💡 **Insight:** Month-to-month customers have the highest churn rate.

### 3️⃣ Tenure-wise Churn Analysis

| Customer Tenure | Churn Rate |
|---|---:|
| 0–12 Months | 🔴 43.17% |
| 13–24 Months | 28.23% |
| 25–36 Months | 28.31% |
| 37–48 Months | 28.04% |
| 49–60 Months | 28.58% |
| 60+ Months | 28.99% |

💡 **Insight:** New customers are more likely to churn, highlighting the importance of early customer engagement.

### 4️⃣ Support Tickets Analysis

| Support Tickets | Churn Rate |
|---|---:|
| 0 | 25.83% |
| 1 | 30.51% |
| 2 | 33.85% |
| 3 | 39.29% |
| 4 | 43.92% |

💡 **Insight:** Customers raising more support tickets generally show higher churn rates.

---

## 💻 SQL Analysis

Performed business-focused SQL analysis using:

- ✅ SELECT, WHERE, GROUP BY, ORDER BY
- ✅ Aggregate Functions
- ✅ CASE WHEN Statements
- ✅ INNER JOIN
- ✅ Common Table Expressions (CTEs)
- ✅ Window Functions
- ✅ RANK() and ROW_NUMBER()

**Example Business Questions:**
- Which contract type has the highest churn?
- Which region has the highest churn rate?
- How does customer tenure affect churn?
- Are repeated support tickets associated with customer churn?

---

## 🐍 Python Analysis

Using Python, I performed:

- Dataset inspection and validation
- Missing value and duplicate checks
- Data cleaning and preprocessing
- Contract-wise churn analysis
- Tenure-wise churn analysis
- Support ticket analysis
- Data visualization using Matplotlib and Seaborn
- Exporting analysis results to CSV

---

## 📊 Power BI Dashboard Features

- 🎯 KPI Cards for total, churned and retained customers
- 📉 Contract-wise churn analysis
- 🌐 Region-wise churn analysis
- 📡 Internet service analysis
- ⏳ Tenure-wise churn analysis
- 🎧 Support ticket analysis
- 💰 Monthly charge analysis
- 🔎 Interactive slicers for business exploration

---

## 💡 Business Recommendations

1. Improve customer onboarding during the first 12 months.
2. Prioritize customers with repeated support issues.
3. Develop retention offers for month-to-month contract customers.
4. Monitor high-churn customer segments regularly.

---

## 📂 Project Structure

```text
Telecom-Customer-Churn-Analytics/
│
├── 📄 telecom_churn_cleaned.csv
├── 🐍 telecom_analysis.py
├── 🗄️ telecom_churn_analytics.sql
├── 🖼️ Dashboard_Screenshot.PNG
└── 📘 README.md
```

---

## 🚀 Conclusion

This project demonstrates an end-to-end Data Analytics workflow using SQL, Python, and Power BI.

It helped me develop practical skills in data cleaning, exploratory analysis, SQL querying, data visualization, dashboard development, and business insight generation.

---

## 👨‍💻 About Me

**Meet Jagani**  
🎓 B.Tech – Information Technology

- 💼 Aspiring Data Analyst
- 🐍 Python | SQL | Power BI | Excel
- 🔗 [GitHub Profile](https://github.com/MeetJagani11)
- 🔗 [LinkedIn Profile](https://www.linkedin.com/in/meet-jagani-53b0243a8/)

---

<p align="center">
  ⭐ If you find this project useful, consider giving it a star!
</p>

<p align="center">
  <b>Made with ❤️ by Meet Jagani</b>
</p>

---

> **Note:** This project uses a synthetic dataset created for learning and portfolio demonstration. Observed relationships indicate associations and do not establish causation.
