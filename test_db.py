from db import get_connection

try:
    conn = get_connection()

    print("MySQL connection successful!")

    cursor = conn.cursor()
    cursor.execute("SHOW TABLES")

    for table in cursor.fetchall():
        print(table)

    cursor.close()
    conn.close()

except Exception as e:
    print("Connection failed:", e)