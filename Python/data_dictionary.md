# Banking Financial Risk Analytics Platform

## Data Dictionary

This document describes the datasets generated for the Banking Financial Risk Analytics Platform. All data is synthetic and generated for educational purposes. No real customer information is used.

---

# Dataset 1: Customer_Details

Purpose:
Stores customer profile information and branch assignment details.

Fields:

1. Customer_ID
   - Data Type: Text
   - Example: CUST0001
   - Description: Unique identifier for each customer.

2. Customer_Name
   - Data Type: Text
   - Example: John Smith
   - Description: Fictional customer name generated using Faker.

3. Age
   - Data Type: Integer
   - Example: 35
   - Description: Customer age.

4. Employment_Type
   - Data Type: Text
   - Allowed Values:
        - Salaried
        - Self-Employed
        - Business
   - Description: Customer employment category.

5. Monthly_Income
   - Data Type: Decimal
   - Example: 65000
   - Description: Monthly income of the customer.

6. City
   - Data Type: Text
   - Example: Hyderabad
   - Description: Customer city.

7. Branch_ID
   - Data Type: Text
   - Example: BR001
   - Description: Branch assigned to the customer.

Relationship:
Branch_ID links Customer_Details to Branch_Details.

---

# Dataset 2: Loan_Applications

Purpose:
Stores information about customer loan applications.

Fields:

1. Loan_ID
   - Data Type: Text
   - Example: LN0001
   - Description: Unique loan identifier.

2. Customer_ID
   - Data Type: Text
   - Example: CUST0001
   - Description: Customer associated with the loan.

3. Loan_Type
   - Data Type: Text
   - Allowed Values:
        - Personal
        - Home
        - Vehicle

4. Loan_Amount
   - Data Type: Decimal
   - Example: 500000

5. Interest_Rate
   - Data Type: Decimal
   - Example: 9.5

6. Loan_Tenure_Months
   - Data Type: Integer
   - Example: 60

7. EMI_Amount
   - Data Type: Decimal
   - Example: 10500

8. Application_Date
   - Data Type: Date

9. Loan_Status
   - Data Type: Text
   - Allowed Values:
        - Approved
        - Rejected
        - Pending

10. Branch_ID
    - Data Type: Text
    - Example: BR001

Relationships:
- Customer_ID links to Customer_Details.
- Branch_ID links to Branch_Details.

---

# Dataset 3: Repayment_History

Purpose:
Tracks loan repayment activity.

Fields:

1. Repayment_ID
   - Data Type: Text
   - Example: RP00001

2. Loan_ID
   - Data Type: Text
   - Example: LN0001

3. Due_Date
   - Data Type: Date

4. Payment_Date
   - Data Type: Date

5. Amount_Due
   - Data Type: Decimal

6. Amount_Paid
   - Data Type: Decimal

7. Payment_Status
   - Data Type: Text
   - Allowed Values:
        - Paid
        - Pending
        - Overdue
        - Partially Paid

Relationship:
Loan_ID links to Loan_Applications.

---

# Dataset 4: Branch_Details

Purpose:
Stores details of bank branches.

Fields:

1. Branch_ID
   - Data Type: Text
   - Example: BR001

2. Branch_Name
   - Data Type: Text
   - Example: Branch_1

3. City
   - Data Type: Text

4. Region
   - Data Type: Text
   - Allowed Values:
        - North
        - South
        - East
        - West

Relationship:
Branch_ID is referenced by Customer_Details and Loan_Applications.

---

# Key Relationships

Customer_Details.Customer_ID
    ↓
Loan_Applications.Customer_ID

Loan_Applications.Loan_ID
    ↓
Repayment_History.Loan_ID

Branch_Details.Branch_ID
    ↓
Customer_Details.Branch_ID

Branch_Details.Branch_ID
    ↓
Loan_Applications.Branch_ID

---

# Data Privacy Statement

All customer names, branch names and financial records are synthetically generated using Python and Faker libraries. The dataset does not contain any real customer information, confidential banking information or personally identifiable information.

---

# Unique Identifier Rules

Customer_ID:
Format = CUST0001, CUST0002, ...

Loan_ID:
Format = LN0001, LN0002, ...

Repayment_ID:
Format = RP00001, RP00002, ...

Branch_ID:
Format = BR001, BR002, ...

All identifiers are generated programmatically to ensure uniqueness and maintain referential integrity across datasets.