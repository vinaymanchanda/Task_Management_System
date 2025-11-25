from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID
from datetime import datetime


class TaskBase(BaseModel):
    title: str = Field(..., max_length=128)
    description: Optional[str] = None


class TaskCreate(TaskBase):
    status: str = Field(default="pending", pattern="^(pending|in-progress|completed)$")


class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, max_length=128)
    status: Optional[str] = Field(None, pattern="^(pending|in-progress|completed)$")


class TaskOut(TaskBase):
    id: UUID
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True
