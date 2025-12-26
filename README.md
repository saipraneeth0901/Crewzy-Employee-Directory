# Crewzy Employee Directory

A containerized full-stack application for managing employee data with secure authentication and intuitive UI.

## Prerequisites

- Docker
- Docker Compose

## Tech Stack

- **Frontend**: React
- **Backend**: FastAPI (Python)
- **Database**: PostgreSQL
- **Authentication**: JWT (JSON Web Tokens)
- **Containerization**: Docker & Docker Compose

## Features

- Secure JWT-based authentication
- Employee management (Create, Read, Update, Delete)
- Real-time search functionality
- Responsive UI with Bootstrap styling
- Containerized deployment

## Setup & Run Instructions

1. Clone the repository
2. Navigate to the project directory
3. Run the application using Docker Compose:

```bash
docker-compose up --build
```

The application will be available at:
- Frontend: http://localhost:3000
- Backend: http://localhost:8000

## Default Credentials

- Email: admin@gmail.com
- Password: admin123

## Database Schema

The application uses PostgreSQL with the following table structure:

### employees table
- id: Primary Key, Auto-increment
- name: String
- email: String, Unique
- role: String
- date_joined: Date

### users table
- id: Primary Key, Auto-increment
- email: String, Unique
- name: String
- role: String
- hashed_password: String
- is_active: Integer

## API Endpoints

### Authentication
- `POST /login` - User login and JWT token generation

### Employees
- `GET /employees` - Get all employees with optional search filtering
- `POST /employees` - Add a new employee (requires authentication)
- `PUT /employees/{id}` - Update an existing employee (requires authentication)
- `DELETE /employees/{id}` - Delete an employee (requires authentication)

## Design Decisions

### Architecture
- **Separation of Concerns**: The application follows a clear separation between frontend and backend, with a RESTful API serving as the communication layer.
- **Containerization**: All services (frontend, backend, database) are containerized for easy deployment and scalability.
- **Authentication**: JWT tokens are used for stateless authentication, ensuring security and scalability.

### Frontend
- **React**: Chosen for its component-based architecture and large ecosystem.
- **Bootstrap**: Used for responsive UI components and styling.
- **Protected Routes**: Implemented with a PrivateRoute component to ensure only authenticated users can access certain pages.

### Backend
- **FastAPI**: Selected for its performance, automatic API documentation, and built-in support for Pydantic models.
- **SQLAlchemy**: Used as the ORM for database operations, providing a Pythonic way to interact with the database.
- **JWT Authentication**: Implemented for secure, stateless user authentication.

### Database
- **PostgreSQL**: Chosen for its robustness, reliability, and advanced features.
- **Connection Pooling**: Configured for optimal performance under load.

### Testing
- **Pytest**: Used for backend unit testing with comprehensive test coverage.
- **TestClient**: FastAPI's TestClient is used for API endpoint testing.

## Running Tests

To run the backend tests:

```bash
docker-compose exec backend pytest
```

Or if running locally:

```bash
cd backend
pip install pytest httpx
pytest
```

## Project Structure

```
crewzy-employee-directory/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── auth.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── init_db.py
│   │   ├── check_db.py
│   │   ├── add_user.py
│   │   ├── schema.sql
│   │   ├── __init__.py
│   │   └── routers/
│   │       ├── employees.py
│   │       └── __init__.py
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── start_server.py
│   └── .dockerignore
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   ├── Dockerfile
│   └── .dockerignore
├── docker-compose.yml
├── .env
└── README.md
```

## Optional Enhancements

- **Hot Reloading**: File changes are automatically reflected in containers
- **UI Styling**: Clean and responsive UI using Bootstrap
- **Additional Testing**: Comprehensive test coverage for backend API
- **User Management**: Role-based access control (Admin vs User)