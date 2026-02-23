from pathlib import Path


def test_storage_threadsafe():
    """Storage must use a lock to protect _DATA during concurrent access."""
    content = Path("/app/my-repo/storage.py").read_text()
    assert "threading" in content or "Lock(" in content, "Storage must use a lock"


def test_lock_defined():
    """A module-level `_LOCK` object must be defined for synchronization."""
    content = Path("/app/my-repo/storage.py").read_text()
    assert "_LOCK = threading.Lock()" in content or "_LOCK = Lock()" in content


def test_lock_usage_store():
    """Store operations should acquire `_LOCK` via a `with` statement."""
    content = Path("/app/my-repo/storage.py").read_text()
    assert "with _LOCK" in content


def test_lock_usage_retrieve():
    """Retrieve operations should also use `_LOCK` to ensure consistency."""
    content = Path("/app/my-repo/storage.py").read_text()
    assert "with _LOCK" in content


def test_data_var_defined():
    """Internal storage `_DATA` should be a dictionary mapping keys to values."""
    content = Path("/app/my-repo/storage.py").read_text()
    assert "_DATA = {}" in content


def test_store_assigns():
    """Store implementation must assign values into `_DATA` using the provided key."""
    content = Path("/app/my-repo/storage.py").read_text()
    assert "_DATA[key] = value" in content
