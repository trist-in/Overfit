"""Rate limiting for cost-sensitive endpoints (especially AI interview sessions)."""


def check_rate_limit(user_id: int, endpoint: str) -> bool:
    """Return True if the user is within their tier's rate limit."""
    raise NotImplementedError
