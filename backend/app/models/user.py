"""User model."""
from sqlalchemy import Column, Integer, String, DateTime, func

from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, nullable=False)
    auth_provider_id = Column(String, unique=True, nullable=False)
    subscription_tier = Column(String, default="free")  # free/paid
    subscription_status = Column(String, default="active")
    created_at = Column(DateTime, server_default=func.now())
