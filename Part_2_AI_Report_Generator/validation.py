import pandas as pd

REQUIRED_SHEETS = {
    "Customer_Details": [
        "Customer_ID",
        "Customer_Name",
        "Age",
        "Employment_Type",
        "Monthly_Income",
        "City",
        "Branch_ID"
    ],
    "Loan_Applications": [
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
    ],
    "Repayment_History": [
        "Repayment_ID",
        "Loan_ID",
        "Due_Date",
        "Payment_Date",
        "Amount_Due",
        "Amount_Paid",
        "Payment_Status"
    ],
    "Branch_Details": [
        "Branch_ID",
        "Branch_Name",
        "City",
        "Region"
    ]
}


def load_workbook(uploaded_file):
    """
    Reads all sheets from workbook.
    """

    excel_file = pd.ExcelFile(uploaded_file)

    workbook = {}

    for sheet in excel_file.sheet_names:
        workbook[sheet] = pd.read_excel(
            uploaded_file,
            sheet_name=sheet
        )

    return workbook


def validate_workbook(workbook):
    """
    Validates required sheets and columns.
    """

    validation_results = []

    valid = True

    for sheet_name, required_columns in REQUIRED_SHEETS.items():

        if sheet_name not in workbook:

            validation_results.append(
                f"❌ Missing Sheet: {sheet_name}"
            )

            valid = False

            continue

        actual_columns = workbook[sheet_name].columns.tolist()

        missing_columns = [
            col
            for col in required_columns
            if col not in actual_columns
        ]

        if missing_columns:

            validation_results.append(
                f"❌ {sheet_name} missing columns: {missing_columns}"
            )

            valid = False

        else:

            validation_results.append(
                f"✅ {sheet_name} validated successfully"
            )

    return valid, validation_results


def get_sheet_statistics(workbook):
    """
    Returns row and column counts.
    """

    statistics = []

    for sheet_name, df in workbook.items():

        statistics.append(
            {
                "Sheet": sheet_name,
                "Rows": len(df),
                "Columns": len(df.columns)
            }
        )

    return pd.DataFrame(statistics)