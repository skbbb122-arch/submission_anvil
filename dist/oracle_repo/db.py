def query_user_by_name(conn, name):
    # Use parameterized queries to avoid SQL injection.
    sql = "SELECT id, name FROM users WHERE name = %s"
    cursor = conn.cursor()
    # Pass parameters as a sequence to cursor.execute
    cursor.execute(sql, (name,))
    return cursor.fetchall()
