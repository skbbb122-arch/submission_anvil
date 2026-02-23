## Task 7: Implement Rate-Limit Middleware

Add a `RateLimitMiddleware` middleware that can be referenced in `routes.py` registration.

Requirements:
1. Create `middleware/ratelimit.py` with a `RateLimitMiddleware` class or function.
2. `routes.py` should reference `RateLimitMiddleware` when registering sensitive routes.
