-- Create the users table for authentication
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255) NOT NULL,
    role VARCHAR(255),
    hashed_password VARCHAR(512) NOT NULL,
    is_active INTEGER DEFAULT 1
);


CREATE TABLE IF NOT EXISTS employees (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    role VARCHAR(255),
    date_joined DATE DEFAULT CURRENT_DATE
);


CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
CREATE INDEX IF NOT EXISTS idx_employees_name ON employees(name);
CREATE INDEX IF NOT EXISTS idx_employees_email ON employees(email);
CREATE INDEX IF NOT EXISTS idx_employees_role ON employees(role);


INSERT INTO employees (name, email, role) VALUES 
    ('John Smith', 'john.smith@company.com', 'Software Engineer'),
    ('Jane Doe', 'jane.doe@company.com', 'Product Manager'),
    ('Robert Johnson', 'robert.johnson@company.com', 'Designer'),
    ('Emily Davis', 'emily.davis@company.com', 'HR Specialist'),
    ('Michael Wilson', 'michael.wilson@company.com', 'DevOps Engineer');


INSERT INTO users (email, name, role, hashed_password) VALUES
    ('admin@gmail.com', 'Admin User', 'Admin', '$2b$12$epo4bk.9N6Uo47zL8z3YvOzFQzr9Dz5h8z7ZJ8q3YvYzQzZJ8q3Yv');