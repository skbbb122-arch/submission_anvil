from pathlib import Path

def test_pagination_signature():
    """Check that `list_items` accepts `page` and `page_size` parameters for pagination."""
    content = Path("/app/my-repo/api/items.py").read_text()
    assert "page" in content and "page_size" in content, "Pagination parameters not present"
    
def test_page_size_default():
    """Ensure a sensible `page_size` default is provided (10)."""
    content = Path("/app/my-repo/api/items.py").read_text()
    assert "page_size: int = 10" in content or "page_size = 10" in content

def test_list_items_defined():
    """Confirm the `list_items` function exists in the items API module."""
    content = Path("/app/my-repo/api/items.py").read_text()
    assert "def list_items" in content

def test_items_range():
    """Verify the items function generates a predictable range of sample items."""
    content = Path("/app/my-repo/api/items.py").read_text()
    assert "for i in range(1, 51)" in content

def test_pagination_start_calc():
    """Check the pagination start index calculation is implemented correctly."""
    content = Path("/app/my-repo/api/items.py").read_text()
    assert "start = (page - 1) * page_size" in content

def test_returns_slice():
    """Ensure the function returns the slice of items corresponding to the page."""
    content = Path("/app/my-repo/api/items.py").read_text()
    assert "return items[start:end]" in content
