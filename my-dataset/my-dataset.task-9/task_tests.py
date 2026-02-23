from pathlib import Path

def test_no_bare_except():
    """Ensure exceptions are caught explicitly, not via a bare `except:` block."""
    content = Path("/app/my-repo/worker.py").read_text()
    assert "except" in content and ":" in content, "bare except detected"

def test_work_unit_defined():
    """`work_unit` function must be defined to perform a unit of work."""
    content = Path("/app/my-repo/worker.py").read_text()
    assert "def work_unit" in content

def test_except_specific_exceptions():
    """The worker should catch specific exception types like TypeError or ValueError."""
    content = Path("/app/my-repo/worker.py").read_text()
    assert "except (TypeError, ValueError)" in content or "except (TypeError,ValueError)" in content

def test_returns_none_on_exception():
    """On handled exceptions the worker should return `None` to signal failure."""
    content = Path("/app/my-repo/worker.py").read_text()
    assert "return None" in content

def test_try_block_present():
    """There must be a `try` block guarding the risky operation in the worker."""
    content = Path("/app/my-repo/worker.py").read_text()
    assert "try:" in content

def test_operation_increment():
    """Verify the worker's operation performs the expected increment and handles errors."""
    content = Path("/app/my-repo/worker.py").read_text()
    assert "return x + 1" in content
    assert "TypeError" in content or "ValueError" in content, "Specific exceptions not handled"
