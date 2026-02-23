"""Vulnerable database helper (uses string interpolation).

This represents the pre-fix (base) implementation for task-2.
"""

def query_user_by_name(conn, name):
    # Vulnerable: interpolates user input directly into SQL
    sql = f"SELECT id, name FROM users WHERE name = '{name}'"
    cursor = conn.cursor()
    cursor.execute(sql)
    return cursor.fetchall()
