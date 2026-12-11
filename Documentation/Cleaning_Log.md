# Data Cleaning Log

## Project
Banking Financial Risk Analytics Platform

## Purpose

This log documents the major data-quality issues identified during Excel cleaning and the actions taken to prepare the dataset for Power BI analysis.

---

## Cleaning Activities

### 1. Duplicate Customer Records

**Issue Identified:**
Duplicate Customer_ID records were intentionally introduced into the raw dataset.

**Action Taken:**
Duplicate records were identified using Customer_ID and duplicate rows were removed while retaining unique customer records.

---

### 2. Missing City Values

**Issue Identified:**
Some customer records contained missing City values.

**Action Taken:**
Blank City values were replaced with "Unknown" to maintain data consistency.

---

### 3. Missing Monthly Income Values

**Issue Identified:**
Customer records contained missing or invalid Monthly_Income values.

**Action Taken:**
Missing income values were replaced using an estimated average income value of 100000.

---

### 4. Invalid Monthly Income Values

**Issue Identified:**
Negative income values were found in the dataset.

Example:

```text
Monthly_Income = -50000
```

**Action Taken:**
Negative income values were treated as invalid records and replaced with an estimated average income value of 100000.

---

### 5. Employment Type Standardization

**Issue Identified:**
Employment type values required validation and consistency checking.

**Action Taken:**
Employment_Type values were standardized to:

- Salaried
- Self-Employed
- Business

---

### 6. City Name Standardization

**Issue Identified:**
City names were reviewed for consistency.

**Action Taken:**
City naming conventions were standardized and missing values were replaced appropriately.

---

### 7. Age Validation

**Issue Identified:**
Customer ages required validation.

**Action Taken:**
Age validation checks were performed using Excel formulas.

Validation Rule:

```text
18 ≤ Age ≤ 70
```

Result:

```text
No invalid age records found.
```

---

### 8. Loan Status Standardization

**Issue Identified:**
Loan status values contained inconsistent labels.

Examples:

```text
Approved
approved
APPROVED
```

**Action Taken:**
Loan status values were standardized using text-cleaning functions.

Standard Values:

- Approved
- Rejected
- Pending

---

### 9. Date Format Review

**Issue Identified:**
Multiple date formats existed within the loan dataset.

Examples:

```text
15/06/2024
2024-06-15
```

**Action Taken:**
Date fields were reviewed and prepared for consistent interpretation during Power BI analysis.

---

### 10. Unusual Loan Amount Values

**Issue Identified:**
An unusually large loan amount was identified.

Example:

```text
999999999
```

**Action Taken:**
The value was documented as intentionally introduced test data and retained for analysis purposes.

---

### 11. Outstanding Amount Calculation

**Issue Identified:**
Outstanding loan balances were not available in the source dataset.

**Action Taken:**
A calculated field was created using:

```text
Outstanding Amount = Amount Due - Amount Paid
```

---

### 12. Overdue Days Calculation

**Issue Identified:**
Repayment delays needed to be measured.

**Action Taken:**
Overdue_Days was calculated using Due_Date and Payment_Date information.

---

### 13. Repayment Classification

**Issue Identified:**
Repayment records required categorization.

**Action Taken:**
Repayment records were classified into:

- Paid
- Pending
- Overdue
- Partially Paid

---

### 14. Risk Categorization

**Issue Identified:**
Management required a rule-based method for identifying repayment risk.

**Action Taken:**
Risk categories were assigned using overdue days.

| Overdue Days | Risk Category |
|-------------|---------------|
| 0 | Low Risk |
| 1 - 30 | Medium Risk |
| 31 - 60 | High Risk |
| Above 60 | Critical Risk |

---

## Final Outcome

The workbook was successfully cleaned, validated, transformed and prepared for Power BI reporting.

Final Output File:

```text
Banking_Risk_Analysis_Final.xlsx
```

The cleaned workbook was subsequently used as the source for Power BI dashboard development.