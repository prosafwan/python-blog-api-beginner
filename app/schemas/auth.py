
from pydantic import BaseModel
from typing import Optional


class UserLogin(BaseModel):
    username: str
    password: str

class UserSingup(BaseModel):
    username: str
    email: str
    password: str

class LoginResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "Bearer"
    is_active: bool
    is_verified: bool

class UserOut(BaseModel):
    id: int
    username: str
    email: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    is_active: bool
    is_verified: bool

    class Config:
        from_attributes = True