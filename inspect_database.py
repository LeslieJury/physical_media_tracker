import os
import mysql.connector


connection = mysql.connector.connect(
    host=os.getenv("MYSQL_HOST"),
    user=os.getenv("MYSQL_USER"),
    password=os.getenv("MYSQL_PASSWORD"),
    database=os.getenv("MYSQL_DATABASE")
)

cursor = connection.cursor()

cursor.execute("SHOW TABLES")
tables = cursor.fetchall()

print("Tables in database:")

for table in tables:
    table_name = table[0]
    print(f"\n--- {table_name} ---")

    cursor.execute(f"DESCRIBE `{table_name}`")

    for column in cursor.fetchall():
        print(column)

cursor.close()
connection.close()