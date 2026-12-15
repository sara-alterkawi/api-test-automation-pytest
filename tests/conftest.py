
import os
import pytest
import requests

# This file contains fixtures for testing the JSONPlaceholder API (https://jsonplaceholder.typicode.com/).
DEFAULT_BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 10


# ---------- Test data ----------

# Returns the base URL of the API used by the tests.
# It reads the BASE_URL environment variable if it exists.
# If not, it uses the default JSONPlaceholder API URL.
# The rstrip("/") removes any trailing slash to avoid duplicate slashes in request URLs.
@pytest.fixture(scope="session")
def base_url():
    """Base URL of the API under test. Override with the BASE_URL env var."""
    return os.environ.get("BASE_URL", DEFAULT_BASE_URL).rstrip("/")


# Creates one HTTP session that is shared across all tests.
# Reusing the same session improves performance and allows common
# HTTP settings, such as headers, to be configured in one place.
# The Accept header tells the API that the client expects JSON responses.
# The session is automatically closed after all tests have finished.
@pytest.fixture(scope="session")
def session():
    """One HTTP session reused by all tests (faster and closer to a real client)."""
    with requests.Session() as s:
        s.headers.update({"Accept": "application/json"})
        yield s


# Provides a reusable helper for sending HTTP GET requests.
# It receives the shared session and the API base URL as dependencies.
# The inner function _get combines the base URL with the requested path,
# applies a default timeout, and sends the GET request.
# Additional keyword arguments can be passed to customize the request.
@pytest.fixture
def get(session, base_url):
    def _get(path, **kwargs):
        return session.get(f"{base_url}{path}", timeout=TIMEOUT, **kwargs)

    return _get


# Provides a reusable helper for sending different types of HTTP requests.
# It receives the HTTP method (GET, POST, PUT, DELETE, etc.)
# and the API endpoint path as arguments.
# The inner function _send combines the base URL with the path,
# applies a default timeout, and sends the request using the shared session.
# Additional keyword arguments allow passing JSON data, parameters, headers, etc.
@pytest.fixture
def send(session, base_url):
    """Generic request helper: send('POST', '/posts', json={...})."""

    def _send(method, path, **kwargs):
        return session.request(method, f"{base_url}{path}", timeout=TIMEOUT, **kwargs)

    return _send
