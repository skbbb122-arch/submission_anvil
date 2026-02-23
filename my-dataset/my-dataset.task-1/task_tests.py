from pathlib import Path


def test_get_profile_in_users_module():
    """Ensure `get_profile` handler is defined in `api/users.py`."""
    content = Path("/app/my-repo/api/users.py").read_text()
    assert "def get_profile" in content, "get_profile not found in api/users.py"


def test_profile_route_registered():
    """Check that the `/profile` route is registered and references `get_profile`."""
    content = Path("/app/my-repo/routes.py").read_text()
    assert "/profile" in content and "get_profile" in content, "Route /profile or handler not registered"


def test_get_profile_default_param():
    """Verify `get_profile` accepts an optional `user_id` parameter for auth simulation."""
    content = Path("/app/my-repo/api/users.py").read_text()
    assert "user_id: int = None" in content or "user_id = None" in content


def test_get_profile_returns_dict():
    """Confirm `get_profile` returns a dictionary-like literal in its implementation."""
    content = Path("/app/my-repo/api/users.py").read_text()
    assert "return {" in content


def test_routes_contains_routes_list():
    """Ensure a `ROUTES` list exists for route registration."""
    content = Path("/app/my-repo/routes.py").read_text()
    assert "ROUTES" in content


def test_routes_registers_profile_handler():
    """Check `ROUTES` contains an entry mapping `/profile` to `get_profile`."""
    content = Path("/app/my-repo/routes.py").read_text()
    assert "get_profile" in content and '"/profile"' in content or "/profile" in content
