
import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",
        database="employeedb"
    )

    if connection.is_connected():
        print("Database connected successfully!")

        cursor = connection.cursor()

        # INSERT SINGLE ROW
        # insert_query = """INSERT INTO employees
        # (EmployeeID, FirstName, LastName, Email, Salary,
        # HireDate, Gender, DepartmentID)
        # VALUES (10, 'Virat', 'Kohli', 'virat@gmail.com',
        # 80000, '2026-11-26', 'M', 1)"""

        # cursor.execute(insert_query)
        # connection.commit()

        # INSERT MULTIPLE ROWS
        # insert_query = """INSERT INTO departments
        # (departmentid, departmentname, location)
        # VALUES (%s, %s, %s)"""

        # values = [
        #     (8, "social media", "Mumbai"),
        #     (9, "PR", "Pune"),
        #     (10, "NGO", "Bangalore")
        # ]

        # cursor.executemany(insert_query, values)
        # connection.commit()

        # FIND RAHUL'S EMPLOYEE ID
        query = "SELECT EmployeeID FROM employees WHERE FirstName = 'Rahul'"

        cursor.execute(query)
        result = cursor.fetchall()

        print("Rahul's EmployeeID:", result)

        # DELETE ROW
        # Uncomment only when you intend to delete
        # the employee and have handled child records.
        # query = "DELETE FROM employees WHERE FirstName = 'Rahul'"
        # cursor.execute(query)
        # connection.commit()

except Error as e:
    print(f"Error occurred: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("Connection closed")

  