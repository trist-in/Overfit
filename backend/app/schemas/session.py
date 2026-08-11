"""Pydantic schemas for AI interview session payloads."""
from pydantic import BaseModel


class SessionMessageIn(BaseModel):
    content: str


class SessionFeedbackOut(BaseModel):
    rubric_scores: dict
    summary: str
