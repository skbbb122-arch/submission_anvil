from pathlib import Path

def test_memoize_present():
    """Verify `lru_cache` is present to memoize expensive computations."""
    content = Path("/app/my-repo/utils/cache.py").read_text()
    assert "lru_cache" in content, "lru_cache not present"

def test_lru_cache_import():
    """Check `lru_cache` is imported from `functools`."""
    content = Path("/app/my-repo/utils/cache.py").read_text()
    assert "from functools import lru_cache" in content

def test_lru_cache_decorator():
    """Ensure the `process_heavy` function is decorated with `@lru_cache`."""
    content = Path("/app/my-repo/utils/cache.py").read_text()
    assert "@lru_cache" in content

def test_process_heavy_defined():
    """Confirm `process_heavy` function is defined in the cache module."""
    content = Path("/app/my-repo/utils/cache.py").read_text()
    assert "def process_heavy" in content

def test_process_heavy_returns_expr():
    """Check that `process_heavy` returns a computed expression (placeholder)."""
    content = Path("/app/my-repo/utils/cache.py").read_text()
    assert "return x * x" in content

def test_maxsize_specified():
    """Ensure the LRU cache has a bounded `maxsize` to control memory usage."""
    content = Path("/app/my-repo/utils/cache.py").read_text()
    assert "maxsize=256" in content
