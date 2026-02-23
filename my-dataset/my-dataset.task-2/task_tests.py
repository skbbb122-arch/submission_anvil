from pathlib import Path

def test_query_uses_parameters():
    content = Path("/app/my-repo/db.py").read_text()
    assert "cursor.execute(" in content, "query not using parameterized execute"

def test_uses_cursor_execute():
    content = Path("/app/my-repo/db.py").read_text()
    assert "cursor = conn.cursor()" in content

def test_passes_parameters_as_sequence():
    content = Path("/app/my-repo/db.py").read_text()
    assert "(name,)" in content or "(name)" in content

def test_select_statement_present():
    content = Path("/app/my-repo/db.py").read_text()
    assert "SELECT id, name FROM users WHERE name" in content

def test_cursor_creation_present():
    content = Path("/app/my-repo/db.py").read_text()
    assert "cursor = conn.cursor()" in content

def test_returns_fetchall():
    content = Path("/app/my-repo/db.py").read_text()
    assert "return cursor.fetchall()" in content


task_tests = [
    {"name": "test_query_uses_parameters", "run": test_query_uses_parameters},
    {"name": "test_uses_cursor_execute", "run": test_uses_cursor_execute},
    {"name": "test_passes_parameters_as_sequence", "run": test_passes_parameters_as_sequence},
    {"name": "test_select_statement_present", "run": test_select_statement_present},
    {"name": "test_cursor_creation_present", "run": test_cursor_creation_present},
    {"name": "test_returns_fetchall", "run": test_returns_fetchall},
]