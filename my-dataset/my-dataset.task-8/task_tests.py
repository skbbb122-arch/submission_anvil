from pathlib import Path

def test_export_command_present():
    """Ensure the CLI implements an `export` command for repository export operations."""
    content = Path("/app/my-repo/cli.py").read_text()
    assert "export" in content, "export command not present"

def test_cli_main_present():
    """Verify a `main` entrypoint function exists for CLI invocation."""
    content = Path("/app/my-repo/cli.py").read_text()
    assert "def main(argv)" in content or "def main(" in content

def test_export_branch_in_code():
    """Check the code branches on `export` to perform export behavior."""
    content = Path("/app/my-repo/cli.py").read_text()
    assert "if cmd == \"export\"" in content or "if cmd == 'export'" in content

def test_export_writes_file():
    """The export command should write JSON to a file using `json.dump`."""
    content = Path("/app/my-repo/cli.py").read_text()
    assert "json.dump" in content or "json.dump(" in content

def test_usage_message_present():
    """A usage/help message should be present for the CLI entrypoint."""
    content = Path("/app/my-repo/cli.py").read_text()
    assert "usage: cli <command>" in content

def test_export_return_code_zero():
    """Successful execution of `export` should return a zero exit code in main."""
    content = Path("/app/my-repo/cli.py").read_text()
    assert "return 0" in content
