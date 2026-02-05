import psycopg2
import pandas as pd
import streamlit as st


def get_connection():
    return psycopg2.connect(
        host=st.secrets["DB_HOST"],
        database=st.secrets["DB_NAME"],
        user=st.secrets["DB_USER"],
        password=st.secrets["DB_PASSWORD"],
        port=st.secrets["DB_PORT"]
    )


def create_table():
    query = """
    CREATE TABLE IF NOT EXISTS transactions (
        id SERIAL PRIMARY KEY,
        date DATE NOT NULL,
        description TEXT,
        category TEXT,
        type TEXT CHECK (type IN ('Income', 'Expense')),
        amount NUMERIC NOT NULL
    );
    """
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(query)
    conn.commit()
    cur.close()
    conn.close()


def insert_transaction(date, description, category, type_, amount):
    query = """
    INSERT INTO transactions (date, description, category, type, amount)
    VALUES (%s, %s, %s, %s, %s);
    """
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(query, (date, description, category, type_, amount))
    conn.commit()
    cur.close()
    conn.close()


def load_transactions():
    query = "SELECT * FROM transactions ORDER BY date;"
    conn = get_connection()
    df = pd.read_sql(query, conn)
    conn.close()
    return df


def delete_transaction(transaction_id):
    query = "DELETE FROM transactions WHERE id = %s;"
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(query, (transaction_id,))
    conn.commit()
    cur.close()
    conn.close()


def clear_all_transactions():
    query = "TRUNCATE TABLE transactions RESTART IDENTITY;"
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(query)
    conn.commit()
    cur.close()
    conn.close()
