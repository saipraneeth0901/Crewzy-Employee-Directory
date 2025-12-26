from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app.models import Employee as EmployeeModel, User
from app.schemas import Employee as EmployeeSchema, EmployeeCreate
from app.auth import get_current_active_user

router = APIRouter()

@router.get("/", response_model=List[EmployeeSchema])
def get_employees(
    search: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Retrieve employees with optional search filtering by name or role.
    """
    query = db.query(EmployeeModel)
    
    if search:
        query = query.filter(
            (EmployeeModel.name.ilike(f"%{search}%")) |
            (EmployeeModel.role.ilike(f"%{search}%"))
        )
    
    employees = query.all()
    return employees


@router.post("/", response_model=EmployeeSchema)
def create_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Create a new employee.
    """
    existing_employee = db.query(EmployeeModel).filter(EmployeeModel.email == employee.email).first()
    if existing_employee:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    db_employee = EmployeeModel(
        name=employee.name,
        email=employee.email,
        role=employee.role
    )
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee


@router.put("/{employee_id}", response_model=EmployeeSchema)
def update_employee(
    employee_id: int,
    employee: EmployeeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Update an existing employee.
    """
    db_employee = db.query(EmployeeModel).filter(EmployeeModel.id == employee_id).first()
    if not db_employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )
    
    existing_employee = db.query(EmployeeModel).filter(
        EmployeeModel.email == employee.email,
        EmployeeModel.id != employee_id
    ).first()
    if existing_employee:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    db_employee.name = employee.name
    db_employee.email = employee.email
    db_employee.role = employee.role
    
    db.commit()
    db.refresh(db_employee)
    return db_employee