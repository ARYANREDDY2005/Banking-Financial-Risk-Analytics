Generate synthetic banking datasets for a fictional bank.

Requirements:

1. Customer_Details
Fields:
Customer_ID, Customer_Name, Age,
Employment_Type, Monthly_Income,
City, Branch_ID

2. Loan_Applications
Fields:
Loan_ID, Customer_ID, Loan_Type,
Loan_Amount, Interest_Rate,
Loan_Tenure_Months, EMI_Amount,
Application_Date, Loan_Status,
Branch_ID

3. Repayment_History
Fields:
Repayment_ID, Loan_ID, Due_Date,
Payment_Date, Amount_Due,
Amount_Paid, Payment_Status

4. Branch_Details
Fields:
Branch_ID, Branch_Name,
City, Region

Rules:
- Use fictional names only
- No real customer data
- Maintain referential integrity
- Customer_ID must be unique
- Loan_ID must be unique
- Repayment_ID must be unique
- Branch_ID must be unique