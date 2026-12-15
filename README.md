# API test automation with pytest

A small learning project: automated tests for a public REST API, written in Python with `pytest` and `requests`, and run automatically with GitHub Actions.

The API under test is [JSONPlaceholder](https://jsonplaceholder.typicode.com), a free fake API made for practice. It answers write requests (POST, PUT, PATCH, DELETE) as if they worked, but it does not store anything. The tests therefore check the API contract (status codes, fields, types, error handling) and not persistence.

## What is tested

22 automated test cases (some parametrized, so 27 test runs) for five resources:

| Area | Examples |
|---|---|
| `/posts` | list and single post, field names and types, content type, filtering, 404 for missing ids, create/update/patch/delete |
| `/users` | basic fields, email format, 404 for a missing user |
| `/comments` | comments belong to the right post, email format |
| `/albums` | expected fields, 404 for a missing album |
| `/todos` | the `completed` field is a boolean |

Positive cases check that the API does what it should. Negative cases check that it fails correctly (for example `404` for ids that do not exist). The full list is in [docs/test_cases.md](docs/test_cases.md) and the approach is described in [docs/test_plan.md](docs/test_plan.md).

## Project structure

```
tests/
  conftest.py                  shared fixtures (base URL, HTTP session, helpers)
  test_posts.py                tests for /posts
  test_users_and_comments.py   tests for /users and /comments
  test_albums_and_todos.py     tests for /albums and /todos
docs/
  test_plan.md                 scope, approach, risks
  test_cases.md                table of all test cases
  bug_report_template.md       template used to report defects
.github/workflows/tests.yml    runs the tests on every push
```

## Run it locally

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
pytest
```

To test another API instance, set the `BASE_URL` environment variable:

```bash
BASE_URL=http://localhost:8000 pytest
```

## Continuous integration

Every push runs the full test suite on GitHub Actions (`.github/workflows/tests.yml`). The result is shown as a green or red check on each commit.

## Notes and limitations

- The target API is a fake service. Because writes are not stored, there are no tests that create something and then read it back.
- `test_create_post_with_empty_body_still_gets_an_id` documents current behaviour: the API accepts an empty POST body without validation. A real API would normally return a `400` here.
- Tests depend on a public service, so a network problem or a change on the service side can make them fail.

## What I learned

- Structuring tests with fixtures and parametrization in pytest.
- Writing a test plan and traceable test cases before automating them.
- Separating positive and negative cases, and testing the contract of an API.
- Running tests in CI with GitHub Actions.