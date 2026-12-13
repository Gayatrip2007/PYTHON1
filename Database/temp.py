
import mysql.connector
from mysql.connector import Error

connection = None
cursor = None

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123"
    )

    if connection.is_connected():
        print("MySQL connected successfully!")

        cursor = connection.cursor()

        # CREATE DATABASE
        cursor.execute("CREATE DATABASE IF NOT EXISTS temp")
        print("DATABASE CREATED SUCCESSFULLY")

        # SELECT DATABASE
        cursor.execute("USE temp")

        # CREATE TABLE
        query = """
        CREATE TABLE IF NOT EXISTS temp_tb(
            name VARCHAR(20),
            email VARCHAR(50)
        )
        """

        cursor.execute(query)
        print("TABLE CREATED SUCCESSFULLY")
 
        query=("DROP TABLE temp_tb")
        cursor.execute(query)
        connection.commit()
    print("TABLE DROP SUCCESSFULLY")  


    query=("CREATE TABLE temp1(name varchar(20),address varchar(25),email varchar(30),phone int)")
    cursor.execute(query)
    connection.commit()
          

except Error as e:
    print("Error occurred:", e)

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None and connection.is_connected():
        connection.close()
        print("Connection closed")
