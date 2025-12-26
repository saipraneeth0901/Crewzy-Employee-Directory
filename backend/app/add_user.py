import sqlite3
from passlib.hash import bcrypt

# Connect to SQLite database
conn = sqlite3.connect('crewzy_employee_db.db')
cursor = conn.cursor()

# Create the users table if it doesn't exist
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT UNIQUE NOT NULL,
        name TEXT NOT NULL,
        role TEXT,
        hashed_password TEXT NOT NULL,
        is_active INTEGER DEFAULT 1
    )
''')

# Hash the password
hashed_password = '$2b$12$epo4bk.9N6Uo47zL8z3YvOzFQzr9Dz5h8z7ZJ8q3YvYzQzZJ8q3Yv'  # This is a bcrypt hash for 'admin123'

# Insert the admin user
try:
    cursor.execute('''
        INSERT OR IGNORE INTO users (email, name, role, hashed_password, is_active)
        VALUES (?, ?, ?, ?, ?)
    ''', ('admin@gmail.com', 'Admin User', 'Admin', hashed_password, 1))
    
    conn.commit()
    print("Admin user added successfully!")
except sqlite3.IntegrityError:
    print("Admin user already exists")

conn.close()