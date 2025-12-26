import sqlite3

# Connect to the database
conn = sqlite3.connect('crewzy_employee_db.db')
cursor = conn.cursor()

# Check if the users table exists and has data
try:
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users';")
    table_exists = cursor.fetchone()
    if table_exists:
        print("Users table exists")
        
        # Check for users
        cursor.execute("SELECT * FROM users;")
        users = cursor.fetchall()
        print(f"Found {len(users)} users in the database:")
        for user in users:
            print(f"  ID: {user[0]}, Email: {user[1]}, Name: {user[2]}, Role: {user[3]}")
    else:
        print("Users table does not exist")
        
    # Check if the employees table exists and has data
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='employees';")
    emp_table_exists = cursor.fetchone()
    if emp_table_exists:
        print("Employees table exists")
        
        # Check for employees
        cursor.execute("SELECT * FROM employees;")
        employees = cursor.fetchall()
        print(f"Found {len(employees)} employees in the database:")
        for emp in employees:
            print(f"  ID: {emp[0]}, Name: {emp[1]}, Email: {emp[2]}, Role: {emp[3]}")
    else:
        print("Employees table does not exist")

except sqlite3.Error as e:
    print(f"Database error: {e}")
finally:
    conn.close()