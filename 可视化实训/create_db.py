import pymysql

try:
    # Connect to the MySQL server
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='991016',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )

    with connection.cursor() as cursor:
        # Create the database if it doesn't exist
        cursor.execute("CREATE DATABASE IF NOT EXISTS user_db")
        print("Database 'user_db' created or already exists.")

        # Switch to the new database
        cursor.execute("USE user_db")

        # Create the users table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(255) NOT NULL UNIQUE,
            password VARCHAR(255) NOT NULL
        )
        """
        cursor.execute(create_table_query)
        print("Table 'users' created or already exists.")

except pymysql.MySQLError as e:
    print(f"Error connecting to MySQL or creating database/table: {e}")

finally:
    if 'connection' in locals() and connection.open:
        connection.close()
        print("MySQL connection closed.")