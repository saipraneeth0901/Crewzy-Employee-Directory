import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db
from app.models import Employee, User
from app.auth import get_password_hash


SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)



def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


@pytest.fixture
def setup_database():
    """Create the database tables before each test"""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def test_create_employee(setup_database):
    """Test creating a new employee"""

    db = TestingSessionLocal()
    test_user = User(
        email="test@example.com",
        name="Test User",
        role="Admin",
        hashed_password=get_password_hash("testpassword"),
        is_active=1
    )
    db.add(test_user)
    db.commit()
    

    login_response = client.post("/login", json={
        "username": "test@example.com",
        "password": "testpassword"
    })
    
    assert login_response.status_code == 200
    token = login_response.json()["access_token"]
    

    response = client.post(
        "/employees/",
        json={
            "name": "John Doe",
            "email": "john.doe@example.com",
            "role": "Developer"
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "John Doe"
    assert data["email"] == "john.doe@example.com"
    assert data["role"] == "Developer"


def test_get_employees(setup_database):
    """Test retrieving employees"""

    db = TestingSessionLocal()
    test_user = User(
        email="test@example.com",
        name="Test User",
        role="Admin",
        hashed_password=get_password_hash("testpassword"),
        is_active=1
    )
    db.add(test_user)
    db.commit()
    

    test_employee = Employee(
        name="Jane Smith",
        email="jane.smith@example.com",
        role="Manager"
    )
    db.add(test_employee)
    db.commit()
    

    login_response = client.post("/login", json={
        "username": "test@example.com",
        "password": "testpassword"
    })
    
    assert login_response.status_code == 200
    token = login_response.json()["access_token"]
    

    response = client.get("/employees/", headers={"Authorization": f"Bearer {token}"})
    
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["name"] == "Jane Smith"


def test_update_employee(setup_database):
    """Test updating an existing employee"""

    db = TestingSessionLocal()
    test_user = User(
        email="test@example.com",
        name="Test User",
        role="Admin",
        hashed_password=get_password_hash("testpassword"),
        is_active=1
    )
    db.add(test_user)
    db.commit()
    

    test_employee = Employee(
        name="Original Name",
        email="original@example.com",
        role="Original Role"
    )
    db.add(test_employee)
    db.commit()
    employee_id = test_employee.id
    

    login_response = client.post("/login", json={
        "username": "test@example.com",
        "password": "testpassword"
    })
    
    assert login_response.status_code == 200
    token = login_response.json()["access_token"]
    

    response = client.put(
        f"/employees/{employee_id}",
        json={
            "name": "Updated Name",
            "email": "updated@example.com",
            "role": "Updated Role"
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated Name"
    assert data["email"] == "updated@example.com"
    assert data["role"] == "Updated Role"


def test_delete_employee(setup_database):
    """Test deleting an employee"""

    db = TestingSessionLocal()
    test_user = User(
        email="test@example.com",
        name="Test User",
        role="Admin",
        hashed_password=get_password_hash("testpassword"),
        is_active=1
    )
    db.add(test_user)
    db.commit()
    

    test_employee = Employee(
        name="To Be Deleted",
        email="tobedeleted@example.com",
        role="Test Role"
    )
    db.add(test_employee)
    db.commit()
    employee_id = test_employee.id
    

    login_response = client.post("/login", json={
        "username": "test@example.com",
        "password": "testpassword"
    })
    
    assert login_response.status_code == 200
    token = login_response.json()["access_token"]
    

    response = client.delete(
        f"/employees/{employee_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 200
    

    get_response = client.get("/employees/", headers={"Authorization": f"Bearer {token}"})
    assert get_response.status_code == 200
    data = get_response.json()
    assert len(data) == 0


def test_employee_search(setup_database):
    """Test searching employees by name or role"""

    db = TestingSessionLocal()
    test_user = User(
        email="test@example.com",
        name="Test User",
        role="Admin",
        hashed_password=get_password_hash("testpassword"),
        is_active=1
    )
    db.add(test_user)
    db.commit()
    

    employee1 = Employee(name="John Developer", email="john@example.com", role="Developer")
    employee2 = Employee(name="Jane Manager", email="jane@example.com", role="Manager")
    db.add_all([employee1, employee2])
    db.commit()
    

    login_response = client.post("/login", json={
        "username": "test@example.com",
        "password": "testpassword"
    })
    
    assert login_response.status_code == 200
    token = login_response.json()["access_token"]
    

    response = client.get("/employees/?search=John", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["name"] == "John Developer"
    

    response = client.get("/employees/?search=Manager", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["name"] == "Jane Manager"