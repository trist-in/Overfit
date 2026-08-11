"""Endpoints for tracking a user's solved/attempted problems."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db

router = APIRouter()


@router.post("/{problem_id}")
def update_progress(problem_id: int, db: Session = Depends(get_db)):
    """Mark a problem as attempted/solved for the current user."""
    raise NotImplementedError


@router.get("/")
def get_user_progress(db: Session = Depends(get_db)):
    raise NotImplementedError
