
import pymysql

try:
    conn = pymysql.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="root",
        database="salessight360",
        connect_timeout=10,
        read_timeout=30,
        write_timeout=30
    )

    with conn.cursor() as cursor:
        cursor.execute("SELECT VERSION(), DATABASE()")
        print("Connection successful:", cursor.fetchone())

        cursor.execute("SELECT COUNT(*) FROM orders")
        print("Orders currently in database:", cursor.fetchone()[0])

    conn.close()

except Exception as e:
    print("Connection failed:", repr(e))
