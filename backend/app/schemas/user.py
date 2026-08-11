"""Pydantic schemas for user payloads."""
from pydantic import BaseModel


class UserOut(BaseModel):
    id: int
    email: str
    subscription_tier: str

    class Config:
        from_attributes = True
