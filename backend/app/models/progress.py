"""UserProgress model — tracks per-user, per-problem status."""
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, func

from app.database import Base


class UserProgress(Base):
    __tablename__ = "user_progress"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    problem_id = Column(Integer, ForeignKey("problems.id"), nullable=False)
    status = Column(String, default="unattempted")  # unattempted/in_progress/solved
    last_visited_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    notes = Column(Text)
