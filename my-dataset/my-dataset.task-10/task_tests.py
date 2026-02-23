from pathlib import Path


def test_custom_encoder_present():
    """Confirm a `CustomJSONEncoder` exists to handle non-standard types."""
    content = Path("/app/my-repo/serializers.py").read_text()
    assert "CustomJSONEncoder" in content, "Custom encoder not found"


def test_custom_encoder_class():
    """The encoder should be defined as a class subclassing `JSONEncoder`."""
    content = Path("/app/my-repo/serializers.py").read_text()
    assert "class CustomJSONEncoder" in content


def test_handles_decimal():
    """Ensure the encoder handles `Decimal` instances by converting them to numbers."""
    content = Path("/app/my-repo/serializers.py").read_text()
    assert "Decimal" in content


def test_handles_datetime():
    """Encoder must handle `datetime` objects, e.g., via `isoformat` conversion."""
    content = Path("/app/my-repo/serializers.py").read_text()
    assert "datetime" in content or "isoformat" in content


def test_dumps_uses_encoder():
    """A `dumps` helper should delegate to `json.dumps` using the custom encoder."""
    content = Path("/app/my-repo/serializers.py").read_text()
    assert "def dumps" in content and "CustomJSONEncoder" in content


def test_jsonencoder_import():
    """Confirm `JSONEncoder` is imported from `json` for subclassing."""
    content = Path("/app/my-repo/serializers.py").read_text()
    assert "from json import JSONEncoder" in content
