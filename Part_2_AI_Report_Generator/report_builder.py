from docx import Document
from docx.shared import Inches
from datetime import datetime


def generate_word_report(
    kpis,
    executive_summary,
    insights_recommendations
):

    document = Document()

    document.add_heading(
        'Banking Financial Risk Analytics Report',
        level=0
    )

    document.add_paragraph(
        f"Generated on: {datetime.now().strftime('%d-%m-%Y %H:%M')}"
    )

    # Executive Summary

    document.add_heading(
        'Executive Summary',
        level=1
    )

    document.add_paragraph(
        executive_summary
    )

    # KPI Section

    document.add_heading(
        'Financial KPI Summary',
        level=1
    )

    document.add_paragraph(
        f"Total Customers: {kpis['Total Customers']}"
    )

    document.add_paragraph(
        f"Total Loans: {kpis['Total Loans']}"
    )

    document.add_paragraph(
        f"Total Loan Amount: ₹{kpis['Total Loan Amount']:,.0f}"
    )

    document.add_paragraph(
        f"Total Amount Due: ₹{kpis['Total Amount Due']:,.0f}"
    )

    document.add_paragraph(
        f"Total Amount Paid: ₹{kpis['Total Amount Paid']:,.0f}"
    )

    document.add_paragraph(
        f"Outstanding Amount: ₹{kpis['Outstanding Amount']:,.0f}"
    )

    document.add_paragraph(
        f"Overdue Accounts: {kpis['Overdue Accounts']}"
    )

    document.add_paragraph(
        f"High Risk Accounts: {kpis['High Risk Accounts']}"
    )

    # Insights

    document.add_heading(
        'Insights and Recommendations',
        level=1
    )

    document.add_paragraph(
        insights_recommendations
    )

    # Closing

    document.add_heading(
        'Management Notes',
        level=1
    )

    document.add_paragraph(
        'This report was automatically generated using the Banking Financial Risk Analytics Platform.'
    )

    output_path = (
        "generated_reports/Banking_Risk_Report.docx"
    )

    document.save(
        output_path
    )

    return output_path