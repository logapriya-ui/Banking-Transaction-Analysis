# Banking Transaction Analysis

## Project Overview
The Banking Transaction Analysis project focuses on analyzing banking transactions to understand transaction patterns, payment trends, transaction statuses, and customer banking activities.

The project uses Python, Pandas, MySQL, and Power BI to clean, validate, analyze, and visualize banking transaction data.

## Project Objectives
- Analyze banking transaction activities.
- Identify successful, failed, pending, and reversed transactions.
- Understand debit and credit transaction patterns.
- Analyze transaction trends by date, time, account type, and channel.
- Identify data quality issues and improve data consistency.
- Build an interactive Power BI dashboard for business insights.

## Tools and Technologies
- Python
- Pandas
- MySQL
- MySQL Connector
- Power BI
- Power Query

## Project Workflow

1. Imported banking transaction data into MySQL.
2. Retrieved transaction data using Python and MySQL Connector.
3. Performed data cleaning and preprocessing using Pandas.
4. Removed duplicate records.
5. Checked missing values and invalid data.
6. Standardized text columns and date/time formats.
7. Created additional columns such as transaction_datetime, transaction_year, transaction_month, and transaction_hour.
8. Loaded the cleaned dataset into Power BI.
9. Created interactive dashboards to analyze banking transactions.

## Data Cleaning and Validation

- Initial working sample: 300 records.
- Removed duplicate records.
- Final cleaned dataset: 279 records.
- Final dataset contains 23 columns.
- Checked missing and empty values.
- Standardized date and time formats.
- Validated transaction-related fields.
- Identified loan and EMI data inconsistencies.

## Key Project Findings

- Successful transactions: 251
- Failed transactions: 16
- Reversed transactions: 6
- Pending transactions: 6
- Debit transactions: 192
- Credit transactions: 87
- Fraud records identified: 1

## Power BI Dashboard

Created an interactive Banking Transaction Dashboard to analyze:

- Total debit and credit amounts.
- Transaction status distribution.
- Account type analysis.
- Transaction type analysis.
- Banking channel analysis.
- KYC status distribution.
- Date-based transaction trends.

Interactive slicers allow users to filter the dashboard by account type and date.

## Project Structure

```text
Banking_Transaction_Analysis/
│
├── data/
│   └── banking_cleaned_data.csv
│
├── powerBI/
│   └── Banking_project.pbix
│
├── banking_project.py
├── README.md
├── requirements.txt
└── .gitignore
```

## How to Run the Project

1. Clone this repository.
2. Install the required Python libraries.

```bash
pip install -r requirements.txt
```

3. Configure your MySQL connection securely.
4. Run the Python script.

```bash
python banking_project.py
```

5. Open the Power BI file to explore the dashboard.

## Conclusion

This project demonstrates practical skills in data extraction, data cleaning, data validation, data analysis, and dashboard development. It provides insights into banking transaction patterns and helps understand transaction performance through interactive visualizations.

## Author

Data Analyst Portfolio Project