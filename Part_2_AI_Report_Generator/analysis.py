import pandas as pd


def calculate_kpis(workbook):

    customer_df = workbook["Customer_Details"]
    loan_df = workbook["Loan_Applications"]
    repayment_df = workbook["Repayment_History"]

    total_customers = customer_df["Customer_ID"].nunique()

    total_loans = loan_df["Loan_ID"].nunique()

    total_loan_amount = loan_df["Loan_Amount"].sum()

    total_amount_due = repayment_df["Amount_Due"].sum()

    total_amount_paid = repayment_df["Amount_Paid"].sum()

    outstanding_amount = (
        repayment_df["Amount_Due"] -
        repayment_df["Amount_Paid"]
    ).sum()

    overdue_accounts = len(
        repayment_df[
            repayment_df["Payment_Status"]
            == "Overdue"
        ]
    )

    high_risk_accounts = 0

    if "Risk_Category" in repayment_df.columns:

        high_risk_accounts = len(
            repayment_df[
                repayment_df["Risk_Category"].isin(
                    [
                        "High Risk",
                        "Critical Risk"
                    ]
                )
            ]
        )

    return {
        "Total Customers": total_customers,
        "Total Loans": total_loans,
        "Total Loan Amount": total_loan_amount,
        "Total Amount Due": total_amount_due,
        "Total Amount Paid": total_amount_paid,
        "Outstanding Amount": outstanding_amount,
        "Overdue Accounts": overdue_accounts,
        "High Risk Accounts": high_risk_accounts
    }


def risk_distribution(workbook):

    repayment_df = workbook["Repayment_History"]

    if "Risk_Category" not in repayment_df.columns:

        return pd.DataFrame()

    return (
        repayment_df["Risk_Category"]
        .value_counts()
        .reset_index()
        .rename(
            columns={
                "index": "Risk Category",
                "Risk_Category": "Count"
            }
        )
    )


def branch_performance(workbook):

    customer_df = workbook["Customer_Details"]

    return (
        customer_df
        .groupby("Branch_ID")
        .size()
        .reset_index(name="Customer Count")
    )


def detect_raw_workbook(workbook):

    issues = []

    customer_df = workbook["Customer_Details"]

    duplicate_customers = len(customer_df) - customer_df["Customer_ID"].nunique()

    if duplicate_customers > 0:

        issues.append(
            f"Duplicate customers detected: {duplicate_customers}"
        )

    if customer_df["Monthly_Income"].min() < 0:

        issues.append(
            "Negative income values detected"
        )

    if (customer_df["Monthly_Income"] == 0).any():

        issues.append(
            "Zero income values detected"
        )

    if customer_df["City"].isna().sum() > 0:

        issues.append(
            "Missing cities detected"
        )

    return issues