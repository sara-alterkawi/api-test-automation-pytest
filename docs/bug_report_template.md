# Bug report template

**Title:** short description of the problem

**Environment:** operating system, Python and pytest version, API base URL, date

**Related test case:** for example TC-11

**Steps to reproduce:**
1. ...
2. ...

**Expected result:** what should happen

**Actual result:** what happened

**Severity:** Low / Medium / High

**Attachments:** log output, screenshot, or the failing request and response

---

## Example (illustrates the format)

**Title:** POST /posts accepts an empty body and returns 201

**Environment:** Ubuntu, Python 3.12, pytest 8, https://jsonplaceholder.typicode.com

**Related test case:** TC-11

**Steps to reproduce:**
1. Send `POST /posts` with the JSON body `{}`.
2. Read the status code and the response body.

**Expected result:** a client error such as 400, because required fields are missing.

**Actual result:** status 201 and a new `id`, with no validation of the input.

**Severity:** Low (JSONPlaceholder is a fake practice API, so this is expected behaviour here but would be a defect in a real system).
