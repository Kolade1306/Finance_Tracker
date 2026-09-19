# Personal Finance Tracker

A lightweight web application designed to help users log daily financial activities, monitor monthly cash flow, and analyze spending patterns. 

Built with **Streamlit**, **Pandas**, and **Plotly**, the app provides a straightforward interface for managing personal finances in Nigerian Naira (₦) with instant visual feedback.

---

## How the Application Works

Access to the platform is managed through an authentication gate (`auth.py`). Once logged in, users can navigate between three primary sections via the sidebar:

### 1. Add Transaction
This page serves as the data entry portal for all financial activity:
- **Income & Expense Logging:** Users record transactions by entering an amount, category (e.g., Salary, Food, Transport), an optional description, and a date.
- **Data Validation:** Prevents accidental submissions by blocking zero/negative amounts and empty category fields.
- **Database Storage:** Entries are automatically formatted and saved to the underlying database.

### 2. Financial Overview (Dashboard)
The dashboard summarizes monthly financial health:
- **Date Filters:** Users can select any recorded Year and Month to isolate specific data.
- **Core Financial Metrics:** Displays live KPI cards showing:
  - ** Income:** Total money earned in the selected period.
  - ** Expenses:** Total money spent in the selected period.
  - ** Savings:** The remaining net surplus (`Income - Expenses`).
- **Interactive Ledger:** A clean, searchable table of all transactions for the selected period.
- **Record Management:** Users can select and remove specific individual transactions by ID if an entry was logged incorrectly.

### 3. Spending Analytics
This section translates raw numbers into visual breakdowns to identify spending habits:
- **Cash Flow Waterfall Chart:** An overall waterfall diagram showing the progression from total earnings, through total expenditures, down to the net remaining balance.
- **Daily Spending Trends:** An interactive line graph that tracks day-by-day expense spikes across the selected month.
- **Category Breakdown:** A dynamic bar chart illustrating which categories consume the most budget, with options to group the data by **Month** or by **Week**.
- **Averages & Run-Rates:** Quick summary cards displaying **Average Weekly Spending** and **Total Monthly Spending**.

---

## Data & Session Controls

The sidebar remains persistent across all screens to provide quick utilities:
- **Global Reset (Danger Zone):** An expandable safety drawer allowing users to permanently wipe all stored transaction history.
- **Logout:** Ends the active session and locks the interface behind the login gate.

---

##  Built With

- **Streamlit** – Application interface, routing, and state management.
- **Pandas** – Data wrangling, aggregation, time-series transformations, and filtering.
- **Plotly Express & Graph Objects** – Interactive line charts, bar plots, and waterfall flow diagrams.
- **Database Layer** – Persistent transaction storage with CRUD operations handled via `database.py`.
