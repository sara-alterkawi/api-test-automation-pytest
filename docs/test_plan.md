# Test plan

## 1. Purpose
Verify that the public JSONPlaceholder REST API behaves as documented for the resources `/posts`, `/users` and `/comments`, using automated tests that can be re-run at any time.

## 2. Scope
In scope:
- Reading data (list, single item, filters)
- Writing data (POST, PUT, PATCH, DELETE), checked as API contract only
- Error handling for ids that do not exist
- Response structure: field names, data types, content type, email format

Out of scope:
- Performance and load testing
- Security testing and authentication (the API has none)
- Persistence of written data (the API does not store writes)
- Resources other than posts, users and comments

## 3. Approach
- Black-box tests against the HTTP interface.
- Test cases are written first (see `test_cases.md`) and each automated test carries its test case id in a comment.
- Each resource has positive cases (expected behaviour) and negative cases (invalid ids, unknown filters, empty input).
- Tests use `pytest` fixtures for the base URL and a shared HTTP session, and parametrization to avoid duplicated code.

## 4. Environment and tools
- Python 3, `pytest`, `requests`
- GitHub Actions runs the suite on every push
- The base URL can be changed with the `BASE_URL` environment variable

## 5. Entry and exit criteria
- Entry: the API is reachable.
- Exit: all test cases have been run and every failure is either fixed or documented with a bug report (see `bug_report_template.md`).

## 6. Risks
- The API is a public third-party service: it can be slow, rate-limited or change without notice, which can cause failing tests that are not real defects.
- Because writes are fake, a passing write test does not prove that data would be stored in a real system.
