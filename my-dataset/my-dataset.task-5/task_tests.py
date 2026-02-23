from pathlib import Path

def test_processor_annotations():
    """Ensure `process_data` includes explicit type annotations for parameters/return."""
    content = Path("/app/my-repo/core/processor.py").read_text()
    assert "process_data" in content and "->" in content, "annotations missing"

def test_return_annotation():
    """Check the function return annotation indicates a mapping of string to int."""
    content = Path("/app/my-repo/core/processor.py").read_text()
    assert "-> dict[str, int]" in content or "-> Dict" in content

def test_param_annotation():
    """Verify the `data` parameter has an explicit typed annotation."""
    content = Path("/app/my-repo/core/processor.py").read_text()
    assert "data: dict[str, int]" in content or "data: Dict" in content

def test_result_var_annotation():
    """Confirm local variable `result` has a type annotation preserving return type."""
    content = Path("/app/my-repo/core/processor.py").read_text()
    assert "result: dict[str, int]" in content or "result: Dict" in content

def test_function_name_present():
    """Ensure the `process_data` function is present in the module."""
    content = Path("/app/my-repo/core/processor.py").read_text()
    assert "process_data" in content

def test_return_statement_present():
    """Check that the function returns the `result` mapping at the end of execution."""
    content = Path("/app/my-repo/core/processor.py").read_text()
    assert "return result" in content
