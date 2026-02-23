## Task 4: Add Pagination to Items Endpoint

Add pagination support to `api/items.py` so callers can request a `page` and `page_size`.

Requirements:
1. `list_items` should accept `page` and `page_size` parameters.
2. The returned list should reflect pagination slice logic.
