"""User account and subscription endpoints."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db

router = APIRouter()


@router.get("/me")
def get_current_user(db: Session = Depends(get_db)):
    raise NotImplementedError
