"""Track model — one of the six curriculum tracks (NumPy/Pandas, Algorithms, Theory, System Design, MLOps, Behavioral)."""
from sqlalchemy import Column, Integer, String, Text

from app.database import Base


class Track(Base):
    __tablename__ = "tracks"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    slug = Column(String, unique=True, nullable=False)
    order = Column(Integer, nullable=False)
    description = Column(Text)
