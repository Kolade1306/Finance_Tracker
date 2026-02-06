import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from auth import login
if not login():
    st.stop()


from database import (
    create_table,
    insert_transaction,
    load_transactions,
    delete_transaction,
    clear_all_transactions
)


create_table()


# import streamlit as st
# st.sidebar.success("Sidebar is working!")
# st.title("Main Page")
# st.write("Welcome to the main page of the Streamlit app.")

# st.page_link("pages/python.py", label="Go to Python Page")
# st.page_link("pages/java.py", label="Go to Java Page")
# st.page_link("pages/css.py", label="Go to CSS Page")
# st.page_link("pages/html.py", label="Go to HTML Page")

# Page config
st.set_page_config(
    page_title="Personal Finance Tracker",
    layout="wide"
)

# App title
st.title("💰 Personal Finance Tracker")

# Sidebar navigation
st.sidebar.header("Navigation")

page = st.sidebar.radio(
    "Go to",
    ["➕ Add Transaction", "📊 Dashboard", "📈 Analytics"]
)

# Page routing
if page == "➕ Add Transaction":
    st.subheader("➕ Add Income or Expense")

    with st.form("transaction_form"):
        transaction_type = st.selectbox(
            "Transaction Type",
            ["Income", "Expense"]
        )

        amount = st.number_input(
            "Amount",
            min_value=0.0,
            format="%.2f"
        )

        category = st.text_input("Category (e.g. Food, Transport, Salary)")
        description = st.text_input("Description (optional)")
        date = st.date_input("Date")

        submitted = st.form_submit_button("Add Transaction")

    if submitted:
        if category.strip() == "" or amount <= 0:
            st.error("Please enter a valid amount and category.")
        else:
            insert_transaction(
                str(date),
                description,
                category,
                transaction_type,
                amount
            )
            st.success("Transaction saved successfully!")
            # st.experimental_rerun()

        # st.write("### Transaction Details")
        # st.write(f"**Type:** {transaction_type}")
        # st.write(f"**Amount:** ₦{amount}")
        # st.write(f"**Category:** {category}")
        # st.write(f"**Description:** {description}")
        # st.write(f"**Date:** {date}")


elif page == "📊 Dashboard":
    st.subheader("📊 Financial Overview")

    df = load_transactions()

    if df.empty:
        st.warning("No transactions yet.")
    else:
        df["date"] = pd.to_datetime(df["date"])
        df["year"] = df["date"].dt.year
        df["month"] = df["date"].dt.month

        # =========================
        # Filters
        # =========================
        st.subheader("🔍 Filter Transactions")

        col1, col2 = st.columns(2)

        with col1:
            selected_year = st.selectbox(
                "Select Year",
                sorted(df["year"].unique(), reverse=True)
            )

        with col2:
            selected_month = st.selectbox(
                "Select Month",
                sorted(df["month"].unique())
            )

        filtered_df = df[
            (df["year"] == selected_year) &
            (df["month"] == selected_month)
        ]

        st.divider()

        # =========================
        # Metrics
        # =========================
        total_income = filtered_df[filtered_df["transaction_type"] == "Income"]["amount"].sum()
        total_expense = filtered_df[filtered_df["transaction_type"] == "Expense"]["amount"].sum()
        savings = total_income - total_expense

        c1, c2, c3 = st.columns(3)
        c1.metric("💵 Income", f"₦{total_income:,.2f}")
        c2.metric("💸 Expenses", f"₦{total_expense:,.2f}")
        c3.metric("💰 Savings", f"₦{savings:,.2f}")

        st.divider()

        # =========================
        # Transactions Table
        # =========================
        st.subheader("📋 Transactions")

        st.dataframe(
            filtered_df.drop(columns=["year", "month"]),
            use_container_width=True
        )

        st.divider()

        # =========================
        # Delete Transaction
        # =========================
        st.subheader("🗑 Delete Transaction")

        transaction_ids = filtered_df["id"].tolist()

        if transaction_ids:
            transaction_to_delete = st.selectbox(
                "Select Transaction ID to Delete",
                transaction_ids
            )

            if st.button("Delete Transaction"):
                delete_transaction(transaction_to_delete)
                st.success("Transaction deleted successfully!")
                st.experimental_rerun()
        else:
            st.info("No transactions available for deletion.")



elif page == "📈 Analytics":
    st.subheader("📈 Spending Analytics")

    st.subheader("💧 Income & Expense Waterfall")

    df = load_transactions()

    if not df.empty:
        df["date"] = pd.to_datetime(df["date"])

        # Optional: filter by month/year if you want consistency
        income_total = df[df["transaction_type"] == "Income"]["amount"].sum()
        expense_total = df[df["transaction_type"] == "Expense"]["amount"].sum()
        net_balance = income_total - expense_total

        waterfall_fig = go.Figure(go.Waterfall(
            name="Finance Flow",
            orientation="v",
            measure=["relative", "relative", "total"],
            x=["Income", "Expenses", "Net Balance"],
            y=[income_total, -expense_total, net_balance],
            text=[
                f"+₦{income_total:,.2f}",
                f"-₦{expense_total:,.2f}",
                f"₦{net_balance:,.2f}"
            ],
            connector={"line": {"dash": "dot"}}
        ))

        waterfall_fig.update_layout(
            title="How Your Money Flows",
            showlegend=False
        )

        st.plotly_chart(waterfall_fig, use_container_width=True)
    else:
        st.info("No transactions available for waterfall chart.")


    df = load_transactions()

    if df.empty:
        st.warning("No data available for analytics.")
    else:
        # =========================
        # Data Preparation
        # =========================
        df["date"] = pd.to_datetime(df["date"])
        expense_df = df[df["transaction_type"] == "Expense"].copy()

        if expense_df.empty:
            st.info("No expense data yet.")
        else:
            expense_df["year"] = expense_df["date"].dt.year
            expense_df["month"] = expense_df["date"].dt.month
            expense_df["week"] = expense_df["date"].dt.isocalendar().week
            expense_df["day"] = expense_df["date"].dt.date

            # =========================
            # Filters
            # =========================
            st.subheader("🔍 Filters")

            col1, col2 = st.columns(2)

            with col1:
                selected_year = st.selectbox(
                    "Select Year",
                    sorted(expense_df["year"].unique(), reverse=True)
                )

            with col2:
                selected_month = st.selectbox(
                    "Select Month",
                    sorted(expense_df["month"].unique())
                )

            filtered_df = expense_df[
                (expense_df["year"] == selected_year) &
                (expense_df["month"] == selected_month)
            ]

            st.divider()

            # =========================
            # 1️⃣ Daily Spending Line Chart
            # =========================
            st.subheader("📆 Daily Spending Trend")

            daily_spending = (
                filtered_df
                .groupby("day")["amount"]
                .sum()
                .reset_index()
            )

            line_chart = px.line(
                daily_spending,
                x="day",
                y="amount",
                markers=True,
                title="Total Amount Spent Per Day"
            )

            st.plotly_chart(line_chart, use_container_width=True)

            st.divider()

            # =========================
            # 2️⃣ Category Spending Column Chart
            # =========================
            st.subheader("📊 Spending by Category")

            col3, col4 = st.columns(2)

            with col3:
                time_filter = st.selectbox(
                    "Group By",
                    ["Month", "Week"]
                )

            if time_filter == "Month":
                category_summary = (
                    filtered_df
                    .groupby("category")["amount"]
                    .sum()
                    .reset_index()
                )
            else:
                category_summary = (
                    filtered_df
                    .groupby(["week", "category"])["amount"]
                    .sum()
                    .reset_index()
                )

            bar_chart = px.bar(
                category_summary,
                x="category",
                y="amount",
                title="Total Spending per Category",
                text="amount"
            )

            st.plotly_chart(bar_chart, use_container_width=True)

            st.divider()

            # =========================
            # 3️⃣ Average Spending Analysis
            # =========================
            st.subheader("📈 Average Spending Analysis")

            weekly_avg = (
                filtered_df
                .groupby("week")["amount"]
                .sum()
                .mean()
            )

            monthly_avg = filtered_df["amount"].sum()

            c1, c2 = st.columns(2)
            c1.metric("📅 Average Weekly Spending", f"₦{weekly_avg:,.2f}")
            c2.metric("🗓 Total Monthly Spending", f"₦{monthly_avg:,.2f}")

st.sidebar.divider()

with st.sidebar.expander("⚠️ Delete All Transactions", expanded=False):
    st.warning("This will permanently delete all transactions.")

    if st.button("🗑 Clear All Transactions"):
        clear_all_transactions()
        st.success("All transactions cleared!")
        st.rerun()


st.sidebar.button(
    "🚪 Logout",
    on_click=lambda: st.session_state.update({"authenticated": False})
)
if not st.session_state.get("authenticated", False):
    st.rerun()

