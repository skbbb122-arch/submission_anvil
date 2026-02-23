from .users import get_user  # placeholder (module-level reference)

def get_user(user_id: int):
    # placeholder to represent existing code
    return {"id": user_id, "name": "alice"}


def get_profile(user_id: int = None):
    """Return a user profile or signal unauthenticated/missing.
    """
    if user_id is None:
        return None
    user = get_user(user_id)
    if not user:
        return None
    return {"id": user["id"], "name": user["name"]}
