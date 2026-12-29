# Copyright (c) 2026 Darshana Vijay Chaudhari
# All rights reserved.
# Unauthorized copying or distribution without permission is prohibited.

import sqlite3

# Connect to database
connection = sqlite3.connect("sql/customer_churn.db")
cursor = connection.cursor()

# Read SQL queries
with open("sql/analysis_queries.sql", "r") as file:
    sql_script = file.read()

# Execute queries one by one
queries = sql_script.split(";")

for query in queries:
    if query.strip():
        cursor.execute(query)

        print("\n" + "=" * 50)
        print("SQL QUERY RESULT")
        print("=" * 50)

        columns = [description[0] for description in cursor.description]
        print(columns)

        for row in cursor.fetchall():
            print(row)

connection.close()

print("\nSQL Analysis Completed Successfully!")