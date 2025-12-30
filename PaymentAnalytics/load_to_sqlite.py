import sqlite3

import pandas as pd

# Connect to SQLite DB (file-based)
conn = sqlite3.connect("payment_analytics.db")

# Load CSVs
fact = pd.read_csv("fct_payments.csv")
dim = pd.read_csv("dim_payment_method.csv")

# Write to DB
fact.to_sql("fct_payments", conn, if_exists="replace", index=False)
dim.to_sql("dim_payment_method", conn, if_exists="replace", index=False)

conn.close()

print("✅ Data loaded into SQLite database")
