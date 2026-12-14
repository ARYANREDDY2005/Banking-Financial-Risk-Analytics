import streamlit as st

from validation import (
    load_workbook,
    validate_workbook,
    get_sheet_statistics
)

from analysis import (
    calculate_kpis,
    risk_distribution,
    branch_performance,
    detect_raw_workbook
)

from ai_report import (
    generate_executive_summary,
    generate_insights_and_recommendations,
    ask_ai_question
)

from report_builder import (
    generate_word_report
)

st.set_page_config(
    page_title="Banking Financial Risk Analytics",
    layout="wide"
)

st.title("🏦 Banking Financial Risk Analytics Platform")

st.markdown(
    """
    Upload the cleaned banking workbook generated in Part 1.
    """
)

uploaded_file = st.file_uploader(
    "Upload Banking_Risk_Analysis_Final.xlsx",
    type=["xlsx"]
)

if uploaded_file:

    workbook = load_workbook(uploaded_file)

    st.success("Workbook uploaded successfully.")

    valid, messages = validate_workbook(workbook)

    st.subheader("Validation Results")

    for message in messages:
        st.write(message)

    if valid:

        st.success("Workbook validation completed.")

        # Data Quality Checks
        issues = detect_raw_workbook(workbook)

        if issues:

            st.warning(
                "⚠ Raw workbook indicators detected"
            )

            for issue in issues:
                st.write(f"- {issue}")

        # KPI Dashboard

        st.subheader("📊 Financial KPI Dashboard")

        kpis = calculate_kpis(workbook)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Customers",
                f"{kpis['Total Customers']:,}"
            )

        with col2:
            st.metric(
                "Total Loans",
                f"{kpis['Total Loans']:,}"
            )

        with col3:
            st.metric(
                "Total Loan Amount",
                f"₹{kpis['Total Loan Amount']:,.0f}"
            )

        col4, col5, col6 = st.columns(3)

        with col4:
            st.metric(
                "Total Amount Due",
                f"₹{kpis['Total Amount Due']:,.0f}"
            )

        with col5:
            st.metric(
                "Total Amount Paid",
                f"₹{kpis['Total Amount Paid']:,.0f}"
            )

        with col6:
            st.metric(
                "Outstanding Amount",
                f"₹{kpis['Outstanding Amount']:,.0f}"
            )

        col7, col8 = st.columns(2)

        with col7:
            st.metric(
                "Overdue Accounts",
                kpis["Overdue Accounts"]
            )

        with col8:
            st.metric(
                "High Risk Accounts",
                kpis["High Risk Accounts"]
            )

        # Executive Summary

        st.subheader("🤖 AI Executive Summary")

        if st.button(
            "Generate Executive Summary"
        ):

            with st.spinner(
                "Generating AI summary..."
            ):

                summary = generate_executive_summary(
                    kpis
                )

                st.session_state["summary"] = summary

                st.write(summary)

        # Insights

        st.subheader(
            "📈 AI Insights & Recommendations"
        )

        if st.button(
            "Generate Insights & Recommendations"
        ):

            with st.spinner(
                "Generating insights..."
            ):

                insights = (
                    generate_insights_and_recommendations(
                        kpis
                    )
                )

                st.session_state["insights"] = insights

                st.write(insights)

        # Ask AI

        st.subheader("💬 Ask AI")

        user_question = st.text_input(
            "Ask a banking question"
        )

        if st.button("Ask AI"):

            if user_question:

                with st.spinner(
                    "Generating answer..."
                ):

                    answer = ask_ai_question(
                        user_question,
                        kpis
                    )

                    st.write(answer)

        # Word Report

        st.subheader(
            "📄 Generate Management Report"
        )

        if st.button(
            "Generate Word Report"
        ):

            if (
                "summary" in st.session_state
                and
                "insights" in st.session_state
            ):

                report_path = generate_word_report(
                    kpis,
                    st.session_state["summary"],
                    st.session_state["insights"]
                )

                st.success(
                    "Report generated successfully."
                )

                with open(
                    report_path,
                    "rb"
                ) as file:

                    st.download_button(
                        label="Download Report",
                        data=file,
                        file_name="Banking_Risk_Report.docx",
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                    )

            else:

                st.warning(
                    "Generate Executive Summary and Insights first."
                )

        # Risk Distribution

        st.subheader(
            "⚠ Risk Distribution"
        )

        risk_df = risk_distribution(
            workbook
        )

        if not risk_df.empty:

            st.dataframe(
                risk_df,
                use_container_width=True
            )

        # Branch Performance

        st.subheader(
            "🏢 Branch Performance"
        )

        branch_df = branch_performance(
            workbook
        )

        st.dataframe(
            branch_df,
            use_container_width=True
        )

        # Workbook Statistics

        st.subheader(
            "📋 Workbook Statistics"
        )

        stats_df = get_sheet_statistics(
            workbook
        )

        st.dataframe(
            stats_df,
            use_container_width=True
        )

        # Preview

        st.subheader(
            "🔍 Data Preview"
        )

        selected_sheet = st.selectbox(
            "Select Sheet",
            list(workbook.keys())
        )

        st.dataframe(
            workbook[selected_sheet].head(),
            use_container_width=True
        )

    else:

        st.error(
            "Workbook validation failed. Please review the errors above."
        )