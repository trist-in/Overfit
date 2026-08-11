"""Problem and Solution models."""
from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, ARRAY
from sqlalchemy.orm import relationship

from app.database import Base


class Problem(Base):
    __tablename__ = "problems"

    id = Column(Integer, primary_key=True)
    track_id = Column(Integer, ForeignKey("tracks.id"), nullable=False)
    title = Column(String, nullable=False)
    difficulty = Column(String, nullable=False)  # easy/medium/hard
    prompt_markdown = Column(Text, nullable=False)
    is_premium = Column(Boolean, default=False)
    tags = Column(ARRAY(String), default=list)

    solutions = relationship("Solution", back_populates="problem")


class Solution(Base):
    __tablename__ = "solutions"

    id = Column(Integer, primary_key=True)
    problem_id = Column(Integer, ForeignKey("problems.id"), nullable=False)
    content_markdown = Column(Text, nullable=False)
    version = Column(Integer, default=1)

    problem = relationship("Problem", back_populates="solutions")
