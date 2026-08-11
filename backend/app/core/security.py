"""Auth helpers — verifying tokens from the managed auth provider (Clerk/Supabase Auth)."""


def get_current_user_id(token: str) -> int:
    raise NotImplementedError
