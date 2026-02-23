## Task 2: Prevent SQL Injection

The `db.query_user_by_name` currently constructs queries using string interpolation. Replace it with a parameterized query using the DB driver's parameter substitution (e.g., `cursor.execute(query, params)`).

Requirements:
1. Update `db.query_user_by_name` to use parameterized calls (no f-strings for SQL).
2. Keep the same function signature.
