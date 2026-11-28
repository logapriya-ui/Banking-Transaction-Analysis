import pandas as pd
import mysql.connector
# import matplotlib.pyplot as plt
# # def fetch():
from dotenv import load_dotenv
import os

load_dotenv()

conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

query = "SELECT * FROM transactions ORDER BY transaction_id LIMIT 300"

df = pd.read_sql(query, conn)
print(df.head())
print("total records:",len(df))
conn.close()

#check shape
print("database_shap:",df.shape)

#check column names
print("columns:",df.columns.tolist)


# #check null values
# Check missing values in each column
print("\nMissing values:")
print(df.isnull().sum())

# Total missing values
print("\nTotal missing values:")
print(df.isnull().sum().sum())
print("null records:",df.isna().sum())
#info
print("database information","\n",df.info())


print("\nStatistical summary:")
print(df.describe())

# Find duplicate records
duplicates = df[df.duplicated(keep=False)]

print("Duplicate rows:", df.duplicated().sum())
print("\nDuplicate records:")
print(duplicates)

# Remove duplicate rows and update DataFrame
df = df.drop_duplicates(ignore_index=True)

print("\nRows after removing duplicates:", len(df))
print("Remaining duplicate rows:", df.duplicated().sum())


df["transaction_date"] = pd.to_datetime(df["transaction_date"],errors="coerce")
print("transaction_date type:",df["transaction_date"].dtype)
print(df["transaction_date"].isnull().sum())

print("Column data type:")
print(df["transaction_date"].dtype)

print("\nSample transaction dates:")
print(df["transaction_date"].head())



print("Transaction Time Data Type:")
print(df["transaction_time"].dtype)


print("\nUnique Transaction Types:")
print(df["transaction_type"].unique())



print("\nTransaction Status Values:")
print(df["transaction_status"].unique())




print("Sample Transaction Times:")
print(df["transaction_time"].head(10))

print("\nUnique Transaction Times:")
print(df["transaction_time"].nunique())

print("\nMissing Transaction Times:")
print(df["transaction_time"].isnull().sum())



df["transaction_time"] = pd.to_datetime(
    df["transaction_time"],
    format="%H:%M",
    errors="coerce"
).dt.time

print("Transaction Time Sample:")
print(df["transaction_time"].head())

print("\nInvalid Time Values:")
print(df["transaction_time"].isnull().sum())





df["transaction_datetime"] = pd.to_datetime(
    df["transaction_date"].astype(str) + " " +
    df["transaction_time"].astype(str),
    errors="coerce"
)

print("Transaction Date & Time:")
print(df[["transaction_date", "transaction_time",
          "transaction_datetime"]].head())

print("\nInvalid DateTime Values:")
print(df["transaction_datetime"].isnull().sum())




# Extract year, month and hour
df["transaction_year"] = df["transaction_datetime"].dt.year

df["transaction_month"] = df["transaction_datetime"].dt.month

df["transaction_hour"] = df["transaction_datetime"].dt.hour

print("New Enriched Columns:")
print(df[[
    "transaction_datetime",
    "transaction_year",
    "transaction_month",
    "transaction_hour"
]].head())

print("\nUpdated Data Shape:")
print(df.shape)


# Identify text columns
text_columns = df.select_dtypes(
    include=["str", "object"]
).columns

print("Text Columns:")
print(text_columns.tolist())

# Check unique values in important columns
for col in ["account_type", "transaction_type",
            "transaction_direction", "transaction_status",
            "channel", "kyc_status"]:
    print(f"\n{col}:")
    print(df[col].unique())



# Standardize text columns by removing extra spaces

# Select only string columns

# Select text columns
text_columns = df.select_dtypes(
    include=["str", "object"]
).columns

# Exclude transaction_time
text_columns = text_columns.drop(
    "transaction_time",
    errors="ignore"
)

# Standardize text values
for col in text_columns:
    df[col] = df[col].str.strip()

print("Text standardization completed!")

print("\nStandardized Columns:")
print(text_columns.tolist())



# Check unwanted spaces in text columns
for col in text_columns:
    space_count = (
        df[col].astype("string").str.contains(
            r"^\s|\s$", na=False
        ).sum()
    )
    print(f"{col}: {space_count} unwanted spaces")

#droping duplicates
df = df.drop_duplicates(ignore_index=True)

print("Final Data Shape:", df.shape)
print("Remaining Duplicates:", df.duplicated().sum())


# Check numeric columns
numeric_columns = df.select_dtypes(
    include="number"
).columns

print("Numeric Columns:")
print(numeric_columns.tolist())

print("\nNumeric Data Summary:")
print(df[numeric_columns].describe())



print("Current Data Shape:", df.shape)

print("\nDuplicate Rows:", df.duplicated().sum())

print("\nNegative Transaction Amounts:",
      (df["transaction_amount"] < 0).sum())

print("\nNegative Account Balances:",
      (df["account_balance"] < 0).sum())

print("\nNegative EMI Amounts:",
      (df["emi_amount"] < 0).sum())

print("\nCredit Score Range:")
print(df["credit_score"].min(), "to",
      df["credit_score"].max())

print("\nHas Loan Values:")
print(df["has_loan"].unique())

print("\nFraud Values:")
print(df["is_fraud"].unique())

print("\nTransaction Hour Range:")
print(df["transaction_hour"].min(), "to",
      df["transaction_hour"].max())

category_columns = [
    "account_type",
    "transaction_type",
    "transaction_direction",
    "transaction_status",
    "channel",
    "kyc_status",
    "loan_type",
    "merchant_category",
    "state"
]

for col in category_columns:
    print(f"\n{col}:")
    print(df[col].value_counts(dropna=False))

print(pd.crosstab(
    df["has_loan"],
    df["loan_type"],
    margins=True
))


loan_issues = df[
    (df["has_loan"] == 1) &
    (df["loan_type"] == "None")
]

print(loan_issues[
    ["transaction_id", "customer_id", "has_loan",
     "loan_type", "emi_amount"]
])


df["loan_data_issue"] = (
    (df["has_loan"] == 1) &
    (df["loan_type"] == "None")
)

print("Loan data issues:", df["loan_data_issue"].sum())
print(df["loan_data_issue"].value_counts())



print("EMI Amount for No Loan:")
print(
    df.loc[df["has_loan"] == 0, "emi_amount"]
    .describe()
)

print("\nEMI Amount for Loan:")
print(
    df.loc[df["has_loan"] == 1, "emi_amount"]
    .describe()
)

print("\nZero EMI with Loan:")
print(
    ((df["has_loan"] == 1) & (df["emi_amount"] == 0)).sum()
)


emi_issues = df[
    ((df["has_loan"] == 0) & (df["emi_amount"] > 0)) |
    ((df["has_loan"] == 1) & (df["emi_amount"] == 0))
]

print(emi_issues[
    ["transaction_id", "customer_id",
     "has_loan", "loan_type", "emi_amount"]
])


df["emi_data_issue"] = (
    ((df["has_loan"] == 0) & (df["emi_amount"] > 0)) |
    ((df["has_loan"] == 1) & (df["emi_amount"] == 0))
)

df["any_data_issue"] = (
    df["loan_data_issue"] | df["emi_data_issue"]
)

print("Loan issues:", df["loan_data_issue"].sum())
print("EMI issues:", df["emi_data_issue"].sum())
print("Total unique records with issues:", df["any_data_issue"].sum())

df.to_csv("banking_cleaned_data.csv", index=False)


status_counts = df["transaction_status"].value_counts()
#
# plt.figure(figsize=(8, 5))
#
# bars = plt.bar(
#     status_counts.index,
#     status_counts.values
# )
#
# plt.title("Bank Transaction Status Analysis")
# plt.xlabel("Transaction Status")
# plt.ylabel("Number of Transactions")
#
# plt.bar_label(bars)
#
# plt.tight_layout()
# plt.show()
#
#
#
# transaction_counts = df["transaction_type"].value_counts()
#
# plt.figure(figsize=(9, 7))
#
# plt.pie(
#     transaction_counts,
#     labels=transaction_counts.index,
#     autopct="%1.1f%%",
#     startangle=90
# )
#
# plt.title("Bank Transaction Type Distribution")
#
# plt.tight_layout()
# plt.show()
#
#
#
#
# daily_transactions = (
#     df.groupby("transaction_date")["transaction_amount"]
#     .sum()
# )
#
# plt.figure(figsize=(10, 5))
#
# plt.plot(
#     daily_transactions.index,
#     daily_transactions.values,
#     marker="o"
# )
#
# plt.title("Daily Banking Transaction Trend")
# plt.xlabel("Transaction Date")
# plt.ylabel("Total Transaction Amount")
#
# plt.xticks(rotation=45)
# plt.grid(True)
#
# plt.tight_layout()
# plt.show()
#
# account_counts = df["account_type"].value_counts()
#
# plt.figure(figsize=(8, 5))
#
# bars = plt.bar(
#     account_counts.index,
#     account_counts.values
# )
#
# plt.title("Bank Account Type Analysis")
# plt.xlabel("Account Type")
# plt.ylabel("Number of Transactions")
#
# plt.bar_label(bars)
#
# plt.tight_layout()
# plt.show()
#
#
# fraud_counts = df["is_fraud"].value_counts().sort_index()
#
# plt.figure(figsize=(7, 5))
#
# bars = plt.bar(
#     ["Non-Fraud", "Fraud"],
#     fraud_counts.values
# )
#
# plt.title("Bank Fraud Transaction Analysis")
# plt.xlabel("Transaction Category")
# plt.ylabel("Number of Transactions")
#
# plt.bar_label(bars)
#
# plt.tight_layout()
# plt.show()