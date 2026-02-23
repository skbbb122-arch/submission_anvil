## Task 6: Make Storage Thread-Safe

The `storage` module is not thread-safe. Introduce a `threading.Lock` and ensure `store` and `retrieve` are safe under concurrent access.

Requirements:
1. Use `threading.Lock()` or similar synchronization.
2. Tests will look for `threading` or `Lock` usage in `storage.py`.
