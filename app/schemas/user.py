from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class UserBase(BaseModel):
    username: str = Field(min_length=1, max_length=50, examples=["naysheila"])
    email: str = Field(min_length=3, max_length=100, examples=["naysheila@example.com"])


class UserCreate(UserBase):
    password_hash: str = Field(min_length=1, max_length=255, examples=["hash_rahasia_123"])


class UserUpdate(UserBase):
    password_hash: str = Field(min_length=1, max_length=255, examples=["hash_baru_456"])


class UserResponse(UserBase):
    model_config = ConfigDict(from_attributes=True)

    id_user: int
    created_at: datetime


class UserListResponse(BaseModel):
    total: int
    items: list[UserResponse]