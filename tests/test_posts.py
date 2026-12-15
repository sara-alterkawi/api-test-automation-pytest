
"""Tests for the /posts resource (test cases TC-01 to TC-14, see docs/test_cases.md)."""
import pytest

# Defines the expected fields in a post response and their corresponding Python data types.
# Each key represents a field name, and each value represents the expected data type.
# This dictionary is used to validate the structure of the API response.
POST_FIELDS = {"userId": int, "id": int, "title": str, "body": str}


# ---------- Reading data ----------

# Tests that requesting all posts returns HTTP 200 (OK)
# and that the response body contains a list.
# This verifies that the API successfully returns the posts collection.
def test_get_all_posts_returns_200_and_a_list(get):  # TC-01
    r = get("/posts")
    assert r.status_code == 200
    assert isinstance(r.json(), list)


# Tests that the API returns exactly 100 posts when requesting all posts.
# This verifies the expected number of records in the JSONPlaceholder dataset.
def test_get_all_posts_returns_100_posts(get):  # TC-02
    assert len(get("/posts").json()) == 100


# Tests that requesting a specific post by its ID returns HTTP 200 (OK).
# It also verifies that the returned post has the correct ID.
# This ensures that the API returns the requested resource.
def test_get_single_post_returns_200(get):  # TC-03
    r = get("/posts/1")
    assert r.status_code == 200
    assert r.json()["id"] == 1


# Tests that a post contains all expected fields with the correct data types.
# pytest.mark.parametrize runs this test separately for each field in POST_FIELDS.
# The field variable represents the field name, while expected_type represents
# the required Python data type.
# The test checks that each field exists and contains a value of the expected type.
@pytest.mark.parametrize("field, expected_type", POST_FIELDS.items())
def test_post_has_expected_fields_and_types(get, field, expected_type):  # TC-04
    data = get("/posts/1").json()
    assert field in data, f"missing field: {field}"
    assert isinstance(data[field], expected_type)


# Tests that the API response has the correct Content-Type header.
# It verifies that the server identifies the response as JSON
# by checking for "application/json" in the Content-Type header.
def test_response_content_type_is_json(get):  # TC-05
    r = get("/posts/1")
    assert "application/json" in r.headers["Content-Type"]


# Tests filtering posts by a specific user ID.
# It sends a GET request with userId=1 as a query parameter.
# The test verifies that the request succeeds, returns at least one post,
# and that every returned post belongs to user ID 1.
def test_filter_posts_by_user_id(get):  # TC-06
    r = get("/posts", params={"userId": 1})
    assert r.status_code == 200
    posts = r.json()
    assert len(posts) > 0
    assert all(p["userId"] == 1 for p in posts)


# ---------- Negative cases ----------

# Tests that requesting posts with invalid or nonexistent IDs returns HTTP 404 (Not Found).
# pytest.mark.parametrize executes the same test with three different IDs:
# 0, 99999, and -1.
# This helps verify how the API handles different invalid resource identifiers.
@pytest.mark.parametrize("post_id", [0, 99999, -1])
def test_nonexistent_post_returns_404(get, post_id):  # TC-07
    assert get(f"/posts/{post_id}").status_code == 404


# Tests that requesting a post using a non-numeric ID returns HTTP 404.
# The endpoint receives "abc" instead of a valid numeric post ID.
# This verifies how the API handles an invalid ID format.
def test_non_numeric_post_id_returns_404(get):  # TC-08
    assert get("/posts/abc").status_code == 404


# Tests filtering posts using a user ID that does not exist.
# The API should still return HTTP 200 because the request is valid,
# but the response should contain an empty list because no posts match the filter.
def test_filter_with_unknown_user_returns_empty_list(get):  # TC-09
    r = get("/posts", params={"userId": 99999})
    assert r.status_code == 200
    assert r.json() == []


# ---------- Writing data ----------
# JSONPlaceholder fakes writes: it answers as if the change happened but
# does not store it. These tests therefore check the API contract (status
# code and echoed data), not persistence.


# Tests creating a new post using an HTTP POST request.
# It sends a JSON payload containing the title, body, and user ID.
# The test verifies that the API returns HTTP 201 (Created),
# that the response contains the same values sent in the request,
# and that an ID is included in the response.
def test_create_post_returns_201_and_echoes_data(send):  # TC-10
    payload = {"title": "my title", "body": "my body", "userId": 1}
    r = send("POST", "/posts", json=payload)
    assert r.status_code == 201
    data = r.json()
    for key, value in payload.items():
        assert data[key] == value
    assert "id" in data


# Tests creating a post with an empty JSON body.
# It documents the current API behaviour: JSONPlaceholder accepts an empty
# payload and returns HTTP 201 with an ID in the response.
# This test checks the observed behaviour rather than expecting input validation.
def test_create_post_with_empty_body_still_gets_an_id(send):  # TC-11
    # Documents current behaviour: the API does not validate input.
    r = send("POST", "/posts", json={})
    assert r.status_code == 201
    assert "id" in r.json()


# Tests updating an existing post using the HTTP PUT method.
# PUT is used to send a complete representation of the resource.
# The test sends updated post data and verifies that the API returns HTTP 200 (OK)
# and that the response contains the updated title.
def test_update_post_with_put_returns_200(send):  # TC-12
    payload = {"id": 1, "title": "new title", "body": "new body", "userId": 1}
    r = send("PUT", "/posts/1", json=payload)
    assert r.status_code == 200
    assert r.json()["title"] == "new title"


# Tests partially updating an existing post using the HTTP PATCH method.
# Unlike PUT, PATCH sends only the fields that need to be changed.
# The test updates the title without sending the other post fields.
# It verifies that the API returns HTTP 200 and the updated title.
def test_partial_update_with_patch_returns_200(send):  # TC-13
    r = send("PATCH", "/posts/1", json={"title": "patched"})
    assert r.status_code == 200
    assert r.json()["title"] == "patched"


# Tests deleting an existing post using the HTTP DELETE method.
# It verifies that the API returns HTTP 200 (OK),
# indicating that the delete request was successfully processed.
# Note that JSONPlaceholder simulates deletion without permanently removing the post.
def test_delete_post_returns_200(send):  # TC-14
    assert send("DELETE", "/posts/1").status_code == 200


# Tests that all posts have unique IDs.
def test_all_posts_have_unique_ids(get):
    posts = get("/posts").json()

    post_ids = [post["id"] for post in posts]

    assert len(post_ids) == len(set(post_ids))