from pydantic import BaseModel
from typing import Optional
from datetime import date

class UserCreate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    country: Optional[str] = None
    username: str
    email: str
    phone: Optional[str] = None
    date_of_birth: Optional[str] = None
    password: str
    is_active: Optional[bool] = True
    is_verified: Optional[bool] = False

class UserUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    country: Optional[str] = None
    phone: Optional[str] = None
    date_of_birth: Optional[date] = None
    email: Optional[str] = None
    username: Optional[str] = None
    password: Optional[str] = None
    is_active: Optional[bool] = None
    is_verified: Optional[bool] = None

class UserResponse(BaseModel): 
    id: Optional[int] = None
    username: str
    email: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    country: Optional[str] = None
    phone: Optional[str] = None
    date_of_birth: Optional[date] = None
    is_active: Optional[bool] = True
    is_verified: Optional[bool] = False
    class Config:
        from_attributes = True
