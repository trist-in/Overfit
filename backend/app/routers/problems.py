"""Endpoints for browsing problems by track/difficulty and reading solutions."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db

router = APIRouter()


@router.get("/")
def list_problems(track: str | None = None, db: Session = Depends(get_db)):
    """List problems, optionally filtered by track slug."""
    raise NotImplementedError


@router.get("/{problem_id}")
def get_problem(problem_id: int, db: Session = Depends(get_db)):
    """Get a single problem, including solution if unlocked for the user."""
    raise NotImplementedError
