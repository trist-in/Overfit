"""InterviewSession and Rubric models (Phase 4)."""
from sqlalchemy import Column, Integer, ForeignKey, DateTime, JSON, func

from app.database import Base


class Rubric(Base):
    __tablename__ = "rubrics"

    id = Column(Integer, primary_key=True)
    problem_id = Column(Integer, ForeignKey("problems.id"), nullable=False)
    criteria = Column(JSON, nullable=False)  # list of {name, weight, description}


class InterviewSession(Base):
    __tablename__ = "interview_sessions"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    problem_id = Column(Integer, ForeignKey("problems.id"), nullable=False)
    transcript = Column(JSON, default=list)
    rubric_scores = Column(JSON)
    created_at = Column(DateTime, server_default=func.now())
    duration_seconds = Column(Integer)
