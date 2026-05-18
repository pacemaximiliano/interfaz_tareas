from enum import Enum
from typing import Optional

from pydantic import BaseModel, field_validator


class StatusEnum(str, Enum):
    pending = "pending"
    done = "done"


class TodoCreate(BaseModel):
    title: str
    description: str

    @field_validator("title", "description")
    @classmethod
    def not_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("must not be empty or blank")
        return v.strip()


class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None

    @field_validator("title", "description", mode="before")
    @classmethod
    def not_blank_if_provided(cls, v):
        if v is not None and not str(v).strip():
            raise ValueError("must not be empty or blank")
        return str(v).strip() if v is not None else v


class TodoResponse(BaseModel):
    id: int
    title: str
    description: str
    status: StatusEnum
    created_at: str
    updated_at: str

    model_config = {"from_attributes": True}
