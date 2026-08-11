"""Business logic for fetching/filtering problems, gating premium content."""


def get_visible_problems(db, track_slug: str | None, user_tier: str):
    """Return problems for a track, respecting free/premium gating."""
    raise NotImplementedError
