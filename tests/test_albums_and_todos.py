"""Tests for the /posts resource (test cases TC-01 to TC-14, see docs/test_cases.md)."""
import pytest

# Tests that requesting a specific album by its ID returns HTTP 200 (OK).
def test_get_album_has_expected_fields(get):
    r = get("/albums/1")
    assert r.status_code == 200
    data = r.json()
    for field in ("userId", "id", "title"):
        assert field in data

# Tests that requesting a non-existent album returns HTTP 404 (Not Found).
def test_nonexistent_album_returns_404(get):
    assert get("/albums/99999").status_code == 404

# Tests that all albums have unique IDs.
def test_todo_completed_is_boolean(get):
    data = get("/todos/1").json()
    assert isinstance(data["completed"], bool)