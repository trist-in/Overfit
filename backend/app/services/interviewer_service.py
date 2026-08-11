"""AI mock-interviewer logic (Phase 4).

Owns: building the system prompt from a problem's rubric, calling the
Anthropic API, parsing structured feedback, and enforcing per-tier
usage caps.
"""


def start_interview(db, user_id: int, problem_id: int):
    raise NotImplementedError


def continue_interview(db, session_id: int, candidate_message: str):
    """Send the candidate's latest response, get the interviewer's follow-up."""
    raise NotImplementedError


def score_session(db, session_id: int):
    """Score a completed session's transcript against the problem's rubric."""
    raise NotImplementedError
