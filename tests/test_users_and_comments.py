
"""Tests for /users and /comments (test cases TC-15 to TC-19, see docs/test_cases.md)."""
import re

# Defines a regular expression pattern used to validate email addresses.
# It checks that an email:
# - Contains at least one character before the @ symbol.
# - Contains a domain name after the @ symbol.
# - Contains a dot followed by at least one character.
# - Does not contain spaces.
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


# Tests that requesting a specific user returns HTTP 200 (OK).
# It also verifies that the response contains the required basic user fields:
# id, name, username, email, and address.
# This ensures that the API returns the expected user information.
def test_get_user_returns_200_and_basic_fields(get):  # TC-15
    r = get("/users/1")
    assert r.status_code == 200
    data = r.json()
    for field in ("id", "name", "username", "email", "address"):
        assert field in data


# Tests that the email address returned for a user follows the expected format.
# It retrieves the user's email from the API response
# and checks whether it matches the EMAIL_PATTERN regular expression.
# The test passes if the email matches the pattern.
def test_user_email_has_valid_format(get):  # TC-16
    assert EMAIL_PATTERN.match(get("/users/1").json()["email"])


# Tests that requesting a user with a nonexistent ID returns HTTP 404 (Not Found).
# It uses an ID that does not exist in the JSONPlaceholder dataset
# to verify that the API handles missing users correctly.
def test_nonexistent_user_returns_404(get):  # TC-17
    assert get("/users/99999").status_code == 404


# Tests that all comments returned for a specific post belong to that post.
# It requests the comments associated with post ID 1.
# The test verifies that:
# - The API returns HTTP 200 (OK).
# - The response contains at least one comment.
# - Every returned comment has postId equal to 1.
# The all() function ensures that no comment belongs to another post.
def test_comments_for_a_post_belong_to_that_post(get):  # TC-18
    r = get("/posts/1/comments")
    assert r.status_code == 200
    comments = r.json()
    assert len(comments) > 0
    assert all(c["postId"] == 1 for c in comments)


# Tests that every comment associated with post ID 1 contains a valid email address.
# It retrieves the comments using postId as a query parameter.
# The test first verifies that the response is not empty.
# Then, it loops through every comment and checks its email against EMAIL_PATTERN.
# If an email does not match the pattern, the assertion fails
# and displays the ID of the comment containing the invalid email.
def test_every_comment_has_a_valid_email(get):  # TC-19
    comments = get("/comments", params={"postId": 1}).json()
    assert comments
    for c in comments:
        assert EMAIL_PATTERN.match(c["email"]), f"bad email in comment {c['id']}"
