# Banking Financial Risk Analytics Platform

## Project Overview

This project was developed as part of the Banking & Financial Services Analytics Capstone Project. The objective was to build an end-to-end Banking Financial Risk Analytics Platform using Generative AI, Python, Microsoft Excel, Power BI, and GitHub.

The project simulates a banking environment where customer, loan, repayment, and branch information must be consolidated and analyzed to identify repayment issues, outstanding balances, portfolio performance, and financial risk trends.

The complete workflow follows:

Python → Excel → Power BI → GitHub

---

# Business Problem

A midsized bank offers Personal Loans, Home Loans, and Vehicle Loans across multiple branches and cities. Management needs a centralized solution to:

- Consolidate banking data from multiple sources.
- Identify data-quality problems.
- Monitor loan portfolio performance.
- Track repayment behavior.
- Analyze overdue and outstanding amounts.
- Categorize financial risk using rule-based risk classifications.
- Support decision-making through interactive dashboards.

---

# Technologies Used

- Python
- Pandas
- NumPy
- Faker
- Microsoft Excel
- Power BI Desktop
- DAX (Data Analysis Expressions)
- Git and GitHub

---

# Project Workflow

## Phase 1 – Dataset Generation (Python)

Synthetic banking data was generated using Python and exported into a multi-sheet Excel workbook.

Generated datasets:

### Customer_Details
Contains customer profile information.

Fields:
- Customer_ID
- Customer_Name
- Age
- Employment_Type
- Monthly_Income
- City
- Branch_ID

### Loan_Applications
Contains loan application information.

Fields:
- Loan_ID
- Customer_ID
- Loan_Type
- Loan_Amount
- Interest_Rate
- Loan_Tenure_Months
- EMI_Amount
- Application_Date
- Loan_Status
- Branch_ID

### Repayment_History
Contains repayment details.

Fields:
- Repayment_ID
- Loan_ID
- Due_Date
- Payment_Date
- Amount_Due
- Amount_Paid
- Payment_Status

### Branch_Details
Contains branch information.

Fields:
- Branch_ID
- Branch_Name
- City
- Region

Intentional data-quality issues were introduced including:

- Missing values
- Duplicate records
- Inconsistent status labels
- Inconsistent date formats
- Unusual numeric values

---

# Phase 2 – Data Cleaning and Preparation (Excel)

The raw workbook was cleaned and transformed using Microsoft Excel.

Activities performed:

- Removed duplicate customer records.
- Handled missing values.
- Standardized city names.
- Standardized loan status values.
- Corrected invalid income records.
- Validated customer ages.
- Calculated Outstanding Amounts.
- Calculated Overdue Days.
- Created repayment classifications.
- Created risk categories.
- Created summary sheets for analysis.

Risk categories were assigned using:

| Overdue Days | Risk Category |
|-------------|---------------|
| 0 | Low Risk |
| 1 – 30 | Medium Risk |
| 31 – 60 | High Risk |
| More than 60 | Critical Risk |

Final output:

**Banking_Risk_Analysis_Final.xlsx**

---

# Phase 3 – Power BI Dashboard Development

The cleaned Excel workbook was imported into Power BI.

## Data Model

Relationships were created between:

- Customer_Details and Loan_Applications
- Loan_Applications and Repayment_History
- Branch_Details and Customer_Details
- Branch_Details and Loan_Applications

---

## DAX Measures Created

- Total Customers
- Total Loans
- Total Loan Amount
- Average Loan Amount
- Total Amount Due
- Total Amount Paid
- Total Outstanding Amount
- Overdue Accounts
- High Risk Accounts
- Overdue Account Percentage

---

# Dashboard Pages

## 1. Executive Financial Overview

Displays:

- Total Customers
- Total Loans
- Total Loan Amount
- Outstanding Amount
- Overdue Accounts
- High Risk Accounts
- Loan Value by Category
- Branch Analysis
- Loan Trends
- Risk Distribution

---

## 2. Loan Portfolio Analysis

Displays:

- Loan Volume by Category
- Loan Value by Category
- Outstanding Amount by Branch
- Loan Amount by City
- Customer Segmentation Analysis
- Loan Status Distribution
- Average Loan Amount by Category

---

## 3. Repayment and Risk Analysis

Displays:

- Monthly Repayment Trends
- Outstanding Amount by Loan Type
- Overdue Accounts by Loan Type
- Risk Distribution
- Risk Categories by Branch
- Repayment Performance by Loan Type

---

# Key Business Insights

1. Vehicle loans represent the largest share of the loan portfolio by loan volume.

2. Outstanding loan balances are concentrated within a limited number of branches and require further review.

3. Critical Risk accounts represent the largest risk group within the repayment portfolio.

4. Several customers maintain multiple active loans, increasing portfolio exposure.

5. Loan portfolio performance varies across cities, indicating differences in lending concentration and risk.

---

# Recommendations

- Monitor Critical Risk accounts more frequently.
- Prioritize branches with high outstanding balances.
- Introduce repayment reminder mechanisms.
- Perform deeper analysis of customers holding multiple loans.
- Conduct branch-level reviews to understand repayment performance trends.

---

# Repository Structure

```text
Banking-Financial-Risk-Analytics/
│
├── Python/
│   ├── generate_banking_data.py
│   ├── ai_prompt.md
│   ├── data_dictionary.md
│   └── data_quality_issues.md
│
├── Excel/
│   ├── Banking_Risk_Analysis_Raw.xlsx
│   └── Banking_Risk_Analysis_Final.xlsx
│
├── PowerBI/
│   └── Banking_Risk_Dashboard.pbix
│
├── Documentation/
│   ├── Cleaning_Log.md
│   └── Business_Insights.md
│
├── Screenshots/
│   ├── Executive_Financial_Overview.png
│   ├── Loan_Portfolio_Analysis.png
│   └── Repayment_and_Risk_Analysis.png
│
└── README.md
```

---
## Part 2 – AI Financial Report Generator

### Overview

Part 2 extends the Banking Financial Risk Analytics Platform by integrating Generative AI capabilities using Streamlit and Ollama.

The application enables management users to upload the cleaned banking workbook, validate data quality, calculate financial KPIs, generate AI-powered summaries, ask business questions in natural language, and generate downloadable management reports.

### Key Features

- Excel Workbook Upload
- Automated Workbook Validation
- Financial KPI Dashboard
- AI Executive Summary Generation
- AI Insights & Recommendations
- Natural Language Q&A
- Word Report Generation
- Local AI Processing using Ollama

### Technologies Used

- Python
- Streamlit
- Pandas
- OpenPyXL
- Ollama
- Qwen 2.5 3B
- Python-Docx

### Questions Successfully Tested

1. How many customers are in the portfolio?
2. What is the total loan amount?
3. How many overdue accounts exist?
4. What is the outstanding amount?
5. What should management focus on?

### Generated Outputs

- Executive Summary
- Business Insights
- Recommendations
- AI Question Answers
- Banking_Risk_Report.docx

# Conclusion

This project demonstrates an end-to-end financial analytics workflow using synthetic banking data. The solution combines Python-based data generation, Excel-based data preparation, Power BI dashboard development, and GitHub-based project management to support banking decision-making through data-driven analysis.
Project repository prepared for final capstone project submission.