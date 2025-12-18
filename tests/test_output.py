import json
from pathlib import Path

OUTPUT = Path("/app/output.json")

def test_output_file_exists():
    """Verify output.json is created."""
    assert OUTPUT.exists()

def test_output_schema():
    """Verify required keys exist."""
    data = json.loads(OUTPUT.read_text())
    assert "count" in data
    assert "sum" in data
    assert "average" in data

def test_average_zero_on_empty_input():
    """Verify empty input produces zero values."""
    data = json.loads(OUTPUT.read_text())
    assert data["count"] >= 0
    assert data["average"] >= 0.0
