from pathlib import Path

def test_ratelimit_middleware_present():
    """Verify ratelimit middleware exists either via import or module file."""
    content = Path("/app/my-repo/middleware/__init__.py").read_text()
    ratelimit = Path("/app/my-repo/middleware/ratelimit.py")
    assert "RateLimitMiddleware" in content or ratelimit.exists()


def test_ratelimit_class_name():
    """The middleware must define a `RateLimitMiddleware` class for rate checks."""
    content = Path("/app/my-repo/middleware/ratelimit.py").read_text()
    assert "class RateLimitMiddleware" in content


def test_allow_method_present():
    """A method to decide allowance (e.g., `allow`) should be present on the class."""
    content = Path("/app/my-repo/middleware/ratelimit.py").read_text()
    assert "def allow(self" in content or "def allow(" in content


def test_init_params_present():
    """Constructor should accept `calls: int` and `period: float` parameters."""
    content = Path("/app/my-repo/middleware/ratelimit.py").read_text()
    assert "calls: int" in content and "period: float" in content


def test_import_in_init():
    """`middleware.__init__` should import `RateLimitMiddleware` for package exports."""
    content = Path("/app/my-repo/middleware/__init__.py").read_text()
    assert "from .ratelimit import RateLimitMiddleware" in content


def test_init_exports_all():
    """Ensure `__all__` exposes `RateLimitMiddleware` for consumers importing the package."""
    content = Path("/app/my-repo/middleware/__init__.py").read_text()
    assert "__all__" in content and "RateLimitMiddleware" in content
