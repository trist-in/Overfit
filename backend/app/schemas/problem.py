"""Pydantic schemas for problem read/write payloads."""
from pydantic import BaseModel


class ProblemOut(BaseModel):
    id: int
    track_id: int
    title: str
    difficulty: str
    is_premium: bool
    tags: list[str]

    class Config:
        from_attributes = True
