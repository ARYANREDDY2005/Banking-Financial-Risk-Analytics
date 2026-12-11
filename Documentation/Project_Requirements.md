# Banking Financial Risk Analytics Platform

## Project Requirements

### Project Objective

Develop a Banking Financial Risk Analytics Platform that demonstrates the complete analytics workflow from data generation to reporting and version control.

The project follows the workflow:

Python → Excel → Power BI → GitHub

The purpose is to generate synthetic banking data, prepare it for analysis, create financial dashboards, identify business insights, and publish the complete solution in GitHub.

---

# Phase 1 – Dataset Generation Using Python

## Objectives

Generate fictional banking datasets and store them in a multi-sheet Excel workbook.

## Required Datasets

### Customer_Details
Fields:
- Customer_ID
- Customer_Name
- Age
- Employment_Type
- Monthly_Income
- City
- Branch_ID

### Loan_Applications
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
Fields:
- Repayment_ID
- Loan_ID
- Due_Date
- Payment_Date
- Amount_Due
- Amount_Paid
- Payment_Status

### Branch_Details
Fields:
- Branch_ID
- Branch_Name
- City
- Region

## Python Deliverables

- AI-generated dataset design prompt
- Data dictionary
- Python data generation program
- Banking_Risk_Analysis_Raw.xlsx
- Data-quality issue documentation

## Required Data Quality Issues

- Missing values
- Duplicate records
- Inconsistent status labels
- Inconsistent date formats
- Unusual numeric values

---

# Phase 2 – Data Cleaning and Financial Preparation

## Objectives

Transform the raw workbook into a clean, analysis-ready dataset.

## Customer Data Cleaning

Requirements:

- Remove duplicate Customer_ID records
- Handle missing values
- Standardize Employment_Type values
- Standardize City values
- Validate Age values
- Review Monthly_Income values
- Maintain consistent formats

## Loan Portfolio Preparation

Requirements:

- Categorize loans
- Calculate total loan amount
- Calculate average loan amount
- Identify highest loan amount
- Summarize application statuses
- Identify customers with multiple loans

## Repayment Analysis

Requirements:

- Calculate Total Amount Due
- Calculate Total Amount Paid
- Calculate Outstanding Amounts
- Calculate Overdue Days
- Identify Missed Payments
- Identify Late Payments
- Classify repayment records

## Risk Categorization

Requirements:

| Overdue Days | Risk Category |
|-------------|---------------|
| 0 | Low Risk |
| 1 – 30 | Medium Risk |
| 31 – 60 | High Risk |
| Above 60 | Critical Risk |

## Excel Deliverables

- Banking_Risk_Analysis_Final.xlsx
- Cleaning_Log
- Loan_Summary
- Repayment_Summary
- Risk_Summary

---

# Phase 3 – Power BI Dashboard Development

## Objectives

Create an interactive financial analytics dashboard.

## Data Model Requirements

Relationships:

Customer_Details → Loan_Applications

Loan_Applications → Repayment_History

Branch_Details → Customer_Details

Branch_Details → Loan_Applications

---

## Required KPIs

- Total Customers
- Total Loans
- Total Loan Amount
- Average Loan Amount
- Total Amount Due
- Total Amount Paid
- Total Outstanding Amount
- Overdue Accounts
- High Risk Accounts
- Overdue Account %

---

## Required Dashboard Pages

### Page 1 – Executive Financial Overview

Requirements:

- KPI cards
- Loan portfolio summary
- Loan trends
- Branch analysis
- Risk overview
- Interactive slicers

### Page 2 – Loan Portfolio Analysis

Requirements:

- Loan value by category
- Loan volume by category
- Outstanding amount by branch
- City analysis
- Employment type analysis
- Loan status analysis

### Page 3 – Repayment and Risk Analysis

Requirements:

- Monthly repayment trends
- Outstanding amount by loan type
- Overdue accounts by loan type
- Risk category distribution
- Risk categories by branch
- Repayment performance by loan type

---

## Business Insight Requirements

Provide at least five business insights supported by dashboard evidence.

Examples:

- Loan categories requiring attention
- High-risk account concentration
- Outstanding balance trends
- Branch-level performance
- Customer borrowing behavior

Provide practical recommendations based on findings.

---

# Phase 4 – GitHub Submission

## Repository Name

Banking-Financial-Risk-Analytics

## Required Activities

- Initialize repository
- Upload all project files
- Create meaningful commits
- Create a documentation branch
- Create a pull request
- Merge into main branch
- Verify no sensitive information exists

---

# Required Repository Structure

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
│   ├── Project_Requirements.md
│   ├── Business_Insights.md
│   └── Cleaning_Log.md
│
├── Screenshots/
│   ├── Executive_Financial_Overview.png
│   ├── Loan_Portfolio_Analysis.png
│   └── Repayment_and_Risk_Analysis.png
│
└── README.md
```

---

# Project Completion Criteria

The project is considered complete when:

- Python datasets are generated successfully.
- Data quality issues are documented.
- Excel cleaning is completed.
- Financial calculations are completed.
- Risk categorizations are completed.
- Power BI dashboards are completed.
- At least five business insights are documented.
- GitHub repository is published.
- Documentation is completed.
- All required project files are available in the repository.