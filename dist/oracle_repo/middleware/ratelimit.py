import time


class RateLimitMiddleware:
    def __init__(self, calls: int = 10, period: float = 1.0):
        self.calls = calls
        self.period = period
        self._timestamps = []

    def allow(self) -> bool:
        now = time.time()
        self._timestamps = [t for t in self._timestamps if now - t < self.period]
        if len(self._timestamps) < self.calls:
            self._timestamps.append(now)
            return True
        return False
