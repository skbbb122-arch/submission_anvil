## Task 1: Add User Profile Endpoint

Add a GET /api/profile endpoint that returns the authenticated user's profile.

Requirements:
1. Add a `get_profile(user_id: int)` function in `api/users.py`.
2. Add a route for `/profile` in `routes.py` and register it in `register_routes`.
3. The handler should return 401 when unauthenticated (presence of `user_id` param simulated), and 404 when user missing.

This task is intentionally challenging: the route should integrate with existing route registration patterns and avoid breaking other routes.
