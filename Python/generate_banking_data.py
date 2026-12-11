import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

# ---------------------------------------------
# CONFIGURATION
# ---------------------------------------------

NUM_CUSTOMERS = 500
NUM_LOANS = 700
NUM_REPAYMENTS = 3000
NUM_BRANCHES = 20

# ---------------------------------------------
# BRANCH DATA
# ---------------------------------------------

cities = [
    "Hyderabad", "Mumbai", "Delhi", "Chennai",
    "Bangalore", "Pune", "Kolkata", "Ahmedabad",
    "Jaipur", "Lucknow"
]

regions = [
    "South", "West", "North", "East"
]

branch_data = []

for i in range(1, NUM_BRANCHES + 1):

    branch_data.append([
        f"BR{i:03}",
        f"Branch_{i}",
        random.choice(cities),
        random.choice(regions)
    ])

branch_df = pd.DataFrame(
    branch_data,
    columns=[
        "Branch_ID",
        "Branch_Name",
        "City",
        "Region"
    ]
)

# ---------------------------------------------
# CUSTOMER DATA
# ---------------------------------------------

employment_types = [
    "Salaried",
    "Self-Employed",
    "Business"
]

customer_rows = []

for i in range(1, NUM_CUSTOMERS + 1):

    customer_rows.append([
        f"CUST{i:04}",
        fake.name(),
        random.randint(21, 65),
        random.choice(employment_types),
        random.randint(20000, 250000),
        random.choice(cities),
        random.choice(branch_df["Branch_ID"].tolist())
    ])

customer_df = pd.DataFrame(
    customer_rows,
    columns=[
        "Customer_ID",
        "Customer_Name",
        "Age",
        "Employment_Type",
        "Monthly_Income",
        "City",
        "Branch_ID"
    ]
)

# ---------------------------------------------
# LOAN DATA
# ---------------------------------------------

loan_types = [
    "Personal",
    "Home",
    "Vehicle"
]

loan_statuses = [
    "Approved",
    "Rejected",
    "Pending"
]

loan_rows = []

for i in range(1, NUM_LOANS + 1):

    customer = random.choice(
        customer_df["Customer_ID"].tolist()
    )

    amount = random.randint(
        100000,
        5000000
    )

    tenure = random.choice(
        [12,24,36,48,60,120,240]
    )

    rate = round(
        random.uniform(7,15),
        2
    )

    emi = round(
        amount / tenure,
        2
    )

    loan_rows.append([
        f"LN{i:04}",
        customer,
        random.choice(loan_types),
        amount,
        rate,
        tenure,
        emi,
        fake.date_between(
            start_date="-3y",
            end_date="today"
        ),
        random.choice(loan_statuses),
        random.choice(
            branch_df["Branch_ID"].tolist()
        )
    ])

loan_df = pd.DataFrame(
    loan_rows,
    columns=[
        "Loan_ID",
        "Customer_ID",
        "Loan_Type",
        "Loan_Amount",
        "Interest_Rate",
        "Loan_Tenure_Months",
        "EMI_Amount",
        "Application_Date",
        "Loan_Status",
        "Branch_ID"
    ]
)

# ---------------------------------------------
# REPAYMENT DATA
# ---------------------------------------------

payment_statuses = [
    "Paid",
    "Pending",
    "Overdue",
    "Partially Paid"
]

repayment_rows = []

for i in range(1, NUM_REPAYMENTS + 1):

    loan = random.choice(
        loan_df["Loan_ID"].tolist()
    )

    due_date = fake.date_between(
        start_date="-2y",
        end_date="today"
    )

    payment_date = due_date + timedelta(
        days=random.randint(-5,90)
    )

    amount_due = random.randint(
        5000,
        100000
    )

    status = random.choice(
        payment_statuses
    )

    if status == "Paid":
        amount_paid = amount_due

    elif status == "Partially Paid":
        amount_paid = amount_due * random.uniform(
            0.2,
            0.8
        )

    elif status == "Pending":
        amount_paid = 0

    else:
        amount_paid = amount_due * random.uniform(
            0,
            0.5
        )

    repayment_rows.append([
        f"RP{i:05}",
        loan,
        due_date,
        payment_date,
        amount_due,
        round(amount_paid,2),
        status
    ])

repayment_df = pd.DataFrame(
    repayment_rows,
    columns=[
        "Repayment_ID",
        "Loan_ID",
        "Due_Date",
        "Payment_Date",
        "Amount_Due",
        "Amount_Paid",
        "Payment_Status"
    ]
)

# ---------------------------------------------
# INTENTIONAL DATA ISSUES
# ---------------------------------------------

customer_df.loc[10,"Monthly_Income"] = np.nan
customer_df.loc[20,"City"] = np.nan

duplicate_row = customer_df.iloc[5]

customer_df = pd.concat(
    [
        customer_df,
        duplicate_row.to_frame().T
    ],
    ignore_index=True
)

loan_df.loc[30,"Loan_Status"] = "approved"
loan_df.loc[31,"Loan_Status"] = "APPROVED"

loan_df.loc[40,"Application_Date"] = "15/06/2024"
loan_df.loc[41,"Application_Date"] = "2024-06-15"

repayment_df.loc[35,"Due_Date"] = "01/07/2024"
repayment_df.loc[36,"Due_Date"] = "2024-07-01"

customer_df.loc[40,"Monthly_Income"] = -50000

loan_df.loc[50,"Loan_Amount"] = 999999999

repayment_df.loc[
    25,
    "Payment_Date"
] = np.nan

# ---------------------------------------------
# EXPORT TO EXCEL
# ---------------------------------------------

file_name = "Banking_Risk_Analysis_Raw.xlsx"

with pd.ExcelWriter(
    file_name,
    engine="openpyxl"
) as writer:

    customer_df.to_excel(
        writer,
        sheet_name="Customer_Details",
        index=False
    )

    loan_df.to_excel(
        writer,
        sheet_name="Loan_Applications",
        index=False
    )

    repayment_df.to_excel(
        writer,
        sheet_name="Repayment_History",
        index=False
    )

    branch_df.to_excel(
        writer,
        sheet_name="Branch_Details",
        index=False
    )

print(
    "Workbook created successfully."
)
print(
    "File:",
    file_name
)