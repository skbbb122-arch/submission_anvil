## Task 9: Improve Error Handling in Worker

Replace the bare `except:` in `worker.py` with specific exception handling and preserve semantics.

Requirements:
1. Catch `TypeError` and `ValueError` explicitly.
2. Do not use a bare except.
