"""Tests for the /albums and /todos resources (TC-20 to TC-22, see docs/test_cases.md)."""
import pytest


# Tests that requesting a specific album by its ID returns HTTP 200 (OK).
# It verifies that the response contains the expected album fields:
# userId, id, and title.
# This ensures that the API returns the basic information required for an album.
def test_get_album_has_expected_fields(get):
    r = get("/albums/1")
    assert r.status_code == 200
    data = r.json()
    for field in ("userId", "id", "title"):
        assert field in data


# Tests that requesting an album with a nonexistent ID returns HTTP 404 (Not Found).
# It uses an ID that does not exist in the JSONPlaceholder dataset.
# This verifies that the API correctly handles requests for missing albums.
def test_nonexistent_album_returns_404(get):
    assert get("/albums/99999").status_code == 404


# Tests that the completed field of a specific TODO item contains a Boolean value.
# It retrieves TODO item number 1 and converts the JSON response into a Python dictionary.
# The isinstance() function checks whether the value of "completed"
# is either True or False (Boolean type).
# This ensures that the API returns the expected data type for the completed field.
def test_todo_completed_is_boolean(get):
    data = get("/todos/1").json()
    assert isinstance(data["completed"], bool)
