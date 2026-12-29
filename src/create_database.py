# Copyright (c) 2026 Darshana Vijay Chaudhari
# All rights reserved.
# Unauthorized copying or distribution without permission is prohibited.

import pandas as pd
import sqlite3

# Load cleaned dataset
df = pd.read_csv("data/cleaned_customer_churn.csv")

# Create SQLite database
connection = sqlite3.connect("sql/customer_churn.db")

# Store dataset as SQL table
df.to_sql("customers", connection, if_exists="replace", index=False)

# Verify database
cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM customers")
total_customers = cursor.fetchone()[0]

print("SQL Database Created Successfully!")
print("Total Customers:", total_customers)

connection.close()