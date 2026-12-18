"""Pydantic request schemas."""
from typing import Optional
from pydantic import BaseModel, Field

class LoginRequest(BaseModel):
    username: str = Field(min_length=1, max_length=120)
    password: str = Field(min_length=1, max_length=256)

class CoursePayload(BaseModel):
    slug: str = Field(min_length=2, max_length=100, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    title: str = Field(min_length=2, max_length=160)
    category: str = Field(default="Development", max_length=60)
    summary: str = Field(default="", max_length=3000)
    duration: str = Field(default="", max_length=60)
    level: str = Field(default="", max_length=80)
    price: Optional[int] = Field(default=None, ge=0)
    status: str = Field(default="Coming soon", max_length=40)
    image_url: str = Field(default="", max_length=500)
    published: bool = True

class ContentPayload(BaseModel):
    slug: str = Field(min_length=2, max_length=100, pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
    title: str = Field(min_length=2, max_length=160)
    category: str = Field(default="", max_length=80)
    summary: str = Field(default="", max_length=5000)
    data: dict = Field(default_factory=dict)
    published: bool = True
