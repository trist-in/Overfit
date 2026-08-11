"""AI mock-interview session endpoints (Phase 4)."""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db

router = APIRouter()


@router.post("/")
def start_session(problem_id: int, db: Session = Depends(get_db)):
    """Start a new AI mock-interview session for a system design problem."""
    raise NotImplementedError


@router.post("/{session_id}/message")
def send_message(session_id: int, db: Session = Depends(get_db)):
    """Send a candidate response and get the interviewer's next follow-up."""
    raise NotImplementedError


@router.get("/{session_id}/feedback")
def get_feedback(session_id: int, db: Session = Depends(get_db)):
    """Retrieve the rubric-scored feedback report for a completed session."""
    raise NotImplementedError
