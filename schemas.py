
from pydantic import BaseModel, EmailStr, Field

from models import UserRole


class UserRegister(BaseModel):
    email: EmailStr
    password: str = Field(
        min_length=6,
        max_length=128
    )


class UserRoleUpdate(BaseModel):
    role: UserRole


class UserResponse(BaseModel):
    id: int
    email: EmailStr
    role: str
