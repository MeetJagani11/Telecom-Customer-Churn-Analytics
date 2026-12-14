# - read_csv() — CSV load karvu.
# - shape — rows ane columns count.
# - head() — first 5 records.
# - info() — datatypes ane non-null values.
# - isnull() — missing values check.
# - duplicated() — duplicate records check.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("telecom_churn_cleaned.csv")
print("Before Cleaning:")
print(df["contract_type"].value_counts())

df["contract_type"] = (
    df["contract_type"]
    .astype(str)
    .str.strip()
    .str.lower()
    .str.replace(r"\s+", " ", regex=True)
)

df["contract_type"] = df["contract_type"].replace({
    "month to month": "Month-to-month",
    "month-to-month": "Month-to-month",
    "one year": "One year",
    "two year": "Two year"
})

print("\nAfter Cleaning:")
print(df["contract_type"].value_counts())

# Basic inspection
print("Dataset Shape:", df.shape)

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:", df.duplicated().sum())

print("\nChurn Distribution:")
print(df["churn"].value_counts())

############################################################################################################

# - groupby() — categories pramane grouping.
# - agg() — multiple calculations.
# - reset_index() — clean tabular output.
# - sort_values() — highest churn first.

# Contract-wise churn analysis

contract_analysis = (
    df.groupby("contract_type")
    .agg(
        total_customers=("customer_id", "count"),
        churned_customers=("churn", lambda x: (x == "Yes").sum())
    )
    .reset_index()
)

contract_analysis["churn_rate_pct"] = (
    contract_analysis["churned_customers"]
    / contract_analysis["total_customers"] * 100
).round(2)

contract_analysis = contract_analysis.sort_values(
    by="churn_rate_pct", ascending=False
)

print("\nContract-wise Churn Analysis:")
print(contract_analysis)

####################################################################################################################

df["tenure_group"] = pd.cut(
    df["tenure_months"],
    bins=[-1, 12, 24, 36, 48, 60, float("inf")],
    labels=[
        "0-12 Months",
        "13-24 Months",
        "25-36 Months",
        "37-48 Months",
        "49-60 Months",
        "60+ Months"
    ]
)

tenure_analysis = (
    df.groupby("tenure_group", observed=False)
    .agg(
        total_customers=("customer_id", "count"),
        churned_customers=("churn", lambda x: (x == "Yes").sum())
    )
    .reset_index()
)

tenure_analysis["churn_rate_pct"] = (
    tenure_analysis["churned_customers"]
    / tenure_analysis["total_customers"] * 100
).round(2)

print("\nTenure-wise Churn Analysis:")
print(tenure_analysis)

#####################################################################################################################

support_analysis = (
    df.groupby("support_tickets_90d")
    .agg(
        total_customers=("customer_id", "count"),
        churned_customers=("churn", lambda x: (x == "Yes").sum())
    )
    .reset_index()
)

support_analysis["churn_rate_pct"] = (
    support_analysis["churned_customers"]
    / support_analysis["total_customers"] * 100
).round(2)

print("\nSupport Tickets-wise Churn Analysis:")
print(support_analysis)

######################################################################################################################

# 1. Contract-wise Churn Rate
plt.figure(figsize=(8, 5))
sns.barplot(
    data=contract_analysis,
    x="contract_type",
    y="churn_rate_pct"
)
plt.title("Churn Rate by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Churn Rate (%)")
plt.tight_layout()
plt.show()


# 2. Tenure-wise Churn Rate
plt.figure(figsize=(9, 5))
sns.barplot(
    data=tenure_analysis,
    x="tenure_group",
    y="churn_rate_pct"
)
plt.title("Churn Rate by Customer Tenure")
plt.xlabel("Tenure Group")
plt.ylabel("Churn Rate (%)")
plt.xticks(rotation=20)
plt.tight_layout()
plt.show()


# 3. Support Tickets vs Churn Rate
plt.figure(figsize=(9, 5))
sns.barplot(
    data=support_analysis,
    x="support_tickets_90d",
    y="churn_rate_pct"
)
plt.title("Churn Rate by Support Tickets")
plt.xlabel("Support Tickets in Last 90 Days")
plt.ylabel("Churn Rate (%)")
plt.tight_layout()
plt.show()
