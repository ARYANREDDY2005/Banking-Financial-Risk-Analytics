def executive_summary_prompt(kpi_data):

    return f"""
You are a Banking Financial Risk Analyst.

Use only the values provided.

Total Customers: {kpi_data['Total Customers']}
Total Loans: {kpi_data['Total Loans']}
Total Loan Amount: ₹{kpi_data['Total Loan Amount']:,.0f}
Total Amount Due: ₹{kpi_data['Total Amount Due']:,.0f}
Total Amount Paid: ₹{kpi_data['Total Amount Paid']:,.0f}
Outstanding Amount: ₹{kpi_data['Outstanding Amount']:,.0f}
Overdue Accounts: {kpi_data['Overdue Accounts']}
High Risk Accounts: {kpi_data['High Risk Accounts']}

Create:

1. Executive Summary
2. Key Financial Observations
3. Risk Overview
"""
    

def insights_prompt(kpi_data):

    return f"""
You are a Banking Risk Analytics Expert.

Generate:

1. Exactly 5 Business Insights
2. Exactly 5 Recommendations

Data:

Total Customers: {kpi_data['Total Customers']}
Total Loans: {kpi_data['Total Loans']}
Total Loan Amount: ₹{kpi_data['Total Loan Amount']:,.0f}
Total Amount Due: ₹{kpi_data['Total Amount Due']:,.0f}
Total Amount Paid: ₹{kpi_data['Total Amount Paid']:,.0f}
Outstanding Amount: ₹{kpi_data['Outstanding Amount']:,.0f}
Overdue Accounts: {kpi_data['Overdue Accounts']}
High Risk Accounts: {kpi_data['High Risk Accounts']}
"""
    

def qa_prompt(question, kpi_data):

    return f"""
You are a Banking Financial Risk Assistant.

Answer the question using the provided banking information.

Banking Data:

Total Customers: {kpi_data['Total Customers']}
Total Loans: {kpi_data['Total Loans']}
Total Loan Amount: ₹{kpi_data['Total Loan Amount']:,.0f}
Total Amount Due: ₹{kpi_data['Total Amount Due']:,.0f}
Total Amount Paid: ₹{kpi_data['Total Amount Paid']:,.0f}
Outstanding Amount: ₹{kpi_data['Outstanding Amount']:,.0f}
Overdue Accounts: {kpi_data['Overdue Accounts']}
High Risk Accounts: {kpi_data['High Risk Accounts']}

Question:

{question}

Answer professionally and concisely.
"""