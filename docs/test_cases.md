# Test cases

| ID | Area | Type | Description | Expected result |
|---|---|---|---|---|
| TC-01 | Posts | Positive | GET /posts | 200 and a JSON list |
| TC-02 | Posts | Positive | GET /posts, count items | 100 posts |
| TC-03 | Posts | Positive | GET /posts/1 | 200 and `id` equals 1 |
| TC-04 | Posts | Positive | Check fields of /posts/1 | `userId`, `id`, `title`, `body` exist with the right types |
| TC-05 | Posts | Positive | Check response header | Content-Type contains `application/json` |
| TC-06 | Posts | Positive | GET /posts?userId=1 | 200 and every post has `userId` 1 |
| TC-07 | Posts | Negative | GET /posts/{0, 99999, -1} | 404 |
| TC-08 | Posts | Negative | GET /posts/abc | 404 |
| TC-09 | Posts | Negative | GET /posts?userId=99999 | 200 and an empty list |
| TC-10 | Posts | Positive | POST /posts with title, body, userId | 201, the sent data is echoed, an `id` is returned |
| TC-11 | Posts | Negative | POST /posts with an empty JSON body | Documents current behaviour: 201 and an `id` (no input validation) |
| TC-12 | Posts | Positive | PUT /posts/1 | 200 and the new title is returned |
| TC-13 | Posts | Positive | PATCH /posts/1 with a new title | 200 and the new title is returned |
| TC-14 | Posts | Positive | DELETE /posts/1 | 200 |
| TC-15 | Users | Positive | GET /users/1 | 200 and fields `id`, `name`, `username`, `email`, `address` exist |
| TC-16 | Users | Positive | Check email of /users/1 | Email matches a valid format |
| TC-17 | Users | Negative | GET /users/99999 | 404 |
| TC-18 | Comments | Positive | GET /posts/1/comments | 200 and every comment has `postId` 1 |
| TC-19 | Comments | Positive | GET /comments?postId=1, check emails | Every comment has a valid email |
| TC-20 | Albums | Positive | GET /albums/1 | 200 and fields `userId`, `id`, `title` exist |
| TC-21 | Albums | Negative | GET /albums/99999 | 404 |
| TC-22 | Todos | Positive | GET /todos/1, check `completed` | `completed` is a boolean |
| TC-23 | Posts | Positive | GET /posts, check ids | Every post has a unique `id` |
