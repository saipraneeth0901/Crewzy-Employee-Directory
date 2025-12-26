from pydantic import BaseModel
from datetime import date, datetime
from typing import Optional


class EmployeeBase(BaseModel):
    name: str
    email: str
    role: Optional[str] = None


class EmployeeCreate(EmployeeBase):
    pass


class Employee(EmployeeBase):
    id: int
    date_joined: date

    class Config:
        from_attributes = True


class UserBase(BaseModel):
    email: str
    name: str
    role: Optional[str] = None


class UserCreate(UserBase):
    password: str
    
    class Config:
        from_attributes = True


class User(UserBase):
    id: int
    is_active: int
    
    class Config:
        from_attributes = True


class UserLogin(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: Optional[str] = None