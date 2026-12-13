# CodeCraftHub API Test Cases

These examples assume the Flask app is running at:

```text
http://127.0.0.1:5000
```

Start the application first:

```cmd
python app.py
```

The commands below are written for **Windows Command Prompt (CMD)**. Each command is on one line.

> The examples assume `courses.json` is empty or does not exist yet, so the first created course receives ID `1`.

---

## 1. Create a course successfully

### Request

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{\"name\":\"Python Flask Fundamentals\",\"description\":\"Learn how to build REST APIs with Flask.\",\"target_date\":\"2027-06-15\",\"status\":\"Not Started\"}"
```

### Expected response

HTTP status:

```text
201 CREATED
```

Example JSON response:

```json
{
  "id": 1,
  "name": "Python Flask Fundamentals",
  "description": "Learn how to build REST APIs with Flask.",
  "target_date": "2027-06-15",
  "status": "Not Started",
  "created_at": "2026-12-13T12:00:00+00:00"
}
```

> The actual `created_at` value will be generated automatically and will be different from the example.

---

## 2. Create a second course

### Request

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{\"name\":\"Database Design\",\"description\":\"Study relational databases, SQL, and data modeling.\",\"target_date\":\"2027-08-20\",\"status\":\"In Progress\"}"
```

### Expected response

HTTP status:

```text
201 CREATED
```

Example JSON response:

```json
{
  "id": 2,
  "name": "Database Design",
  "description": "Study relational databases, SQL, and data modeling.",
  "target_date": "2027-08-20",
  "status": "In Progress",
  "created_at": "2026-12-13T12:01:00+00:00"
}
```

The actual `created_at` value will be different.

---

# GET Tests

## 3. Get all courses

### Request

```cmd
curl -i -X GET http://127.0.0.1:5000/api/courses
```

### Expected response

HTTP status:

```text
200 OK
```

Example JSON response:

```json
[
  {
    "id": 1,
    "name": "Python Flask Fundamentals",
    "description": "Learn how to build REST APIs with Flask.",
    "target_date": "2027-06-15",
    "status": "Not Started",
    "created_at": "2026-12-13T12:00:00+00:00"
  },
  {
    "id": 2,
    "name": "Database Design",
    "description": "Study relational databases, SQL, and data modeling.",
    "target_date": "2027-08-20",
    "status": "In Progress",
    "created_at": "2026-12-13T12:01:00+00:00"
  }
]
```

The actual timestamps will be different.

---

## 4. Get one course

### Request

```cmd
curl -i -X GET http://127.0.0.1:5000/api/courses/1
```

### Expected response

HTTP status:

```text
200 OK
```

Example JSON response:

```json
{
  "id": 1,
  "name": "Python Flask Fundamentals",
  "description": "Learn how to build REST APIs with Flask.",
  "target_date": "2027-06-15",
  "status": "Not Started",
  "created_at": "2026-12-13T12:00:00+00:00"
}
```

---

# PUT Tests

The `PUT` endpoint in the provided `app.py` supports partial updates. You can update one or more of the following fields:

- `name`
- `description`
- `target_date`
- `status`

The `id` and `created_at` fields cannot be changed.

## 5. Update a course successfully

### Request

```cmd
curl -i -X PUT http://127.0.0.1:5000/api/courses/1 -H "Content-Type: application/json" -d "{\"name\":\"Advanced Python Flask\",\"description\":\"Build and test production-ready Flask APIs.\",\"target_date\":\"2027-07-30\",\"status\":\"In Progress\"}"
```

### Expected response

HTTP status:

```text
200 OK
```

Example JSON response:

```json
{
  "id": 1,
  "name": "Advanced Python Flask",
  "description": "Build and test production-ready Flask APIs.",
  "target_date": "2027-07-30",
  "status": "In Progress",
  "created_at": "2026-12-13T12:00:00+00:00"
}
```

The original `created_at` value remains unchanged.

---

## 6. Partially update only the status

### Request

```cmd
curl -i -X PUT http://127.0.0.1:5000/api/courses/2 -H "Content-Type: application/json" -d "{\"status\":\"Completed\"}"
```

### Expected response

HTTP status:

```text
200 OK
```

Example JSON response:

```json
{
  "id": 2,
  "name": "Database Design",
  "description": "Study relational databases, SQL, and data modeling.",
  "target_date": "2027-08-20",
  "status": "Completed",
  "created_at": "2026-12-13T12:01:00+00:00"
}
```

---

# DELETE Tests

## 7. Delete a course successfully

### Request

```cmd
curl -i -X DELETE http://127.0.0.1:5000/api/courses/2
```

### Expected response

HTTP status:

```text
200 OK
```

Example JSON response:

```json
{
  "message": "Course deleted successfully.",
  "course": {
    "id": 2,
    "name": "Database Design",
    "description": "Study relational databases, SQL, and data modeling.",
    "target_date": "2027-08-20",
    "status": "Completed",
    "created_at": "2026-12-13T12:01:00+00:00"
  }
}
```

---

## 8. Confirm the course was deleted

### Request

```cmd
curl -i -X GET http://127.0.0.1:5000/api/courses/2
```

### Expected response

HTTP status:

```text
404 NOT FOUND
```

Expected JSON:

```json
{
  "error": "Course not found."
}
```

---

# POST Error Tests

## 9. Missing required fields

This request only supplies `name`. The fields `description`, `target_date`, and `status` are missing.

### Request

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{\"name\":\"Incomplete Course\"}"
```

### Expected response

HTTP status:

```text
400 BAD REQUEST
```

Expected JSON:

```json
{
  "error": "Missing required field(s): description, target_date, status."
}
```

---

## 10. Empty JSON object

### Request

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{}"
```

### Expected response

HTTP status:

```text
400 BAD REQUEST
```

Expected JSON:

```json
{
  "error": "Request body must contain valid, non-empty JSON."
}
```

---

## 11. Invalid JSON body

### Request

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{invalid json}"
```

### Expected response

HTTP status:

```text
400 BAD REQUEST
```

Expected JSON:

```json
{
  "error": "Request body must contain valid, non-empty JSON."
}
```

---

## 12. Invalid status value

The only valid status values are:

- `Not Started`
- `In Progress`
- `Completed`

### Request

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{\"name\":\"Invalid Status Course\",\"description\":\"This request uses an unsupported status.\",\"target_date\":\"2027-09-01\",\"status\":\"Pending\"}"
```

### Expected response

HTTP status:

```text
400 BAD REQUEST
```

Expected JSON:

```json
{
  "error": "status must be one of: Completed, In Progress, Not Started."
}
```

---

## 13. Invalid target date format

The date must use `YYYY-MM-DD`.

### Request

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{\"name\":\"Invalid Date Course\",\"description\":\"This request uses the wrong date format.\",\"target_date\":\"06/15/2027\",\"status\":\"Not Started\"}"
```

### Expected response

HTTP status:

```text
400 BAD REQUEST
```

Expected JSON:

```json
{
  "error": "target_date must use YYYY-MM-DD format."
}
```

---

## 14. Invalid calendar date

This date has the correct format but is not a real calendar date.

### Request

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{\"name\":\"Invalid Calendar Date\",\"description\":\"This request uses a date that does not exist.\",\"target_date\":\"2027-02-30\",\"status\":\"Not Started\"}"
```

### Expected response

HTTP status:

```text
400 BAD REQUEST
```

Expected JSON:

```json
{
  "error": "target_date must be a valid calendar date."
}
```

---

## 15. Empty name

### Request

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{\"name\":\"   \",\"description\":\"A course with an invalid name.\",\"target_date\":\"2027-10-10\",\"status\":\"Not Started\"}"
```

### Expected response

HTTP status:

```text
400 BAD REQUEST
```

Expected JSON:

```json
{
  "error": "name is required and must be a non-empty string."
}
```

---

## 16. Empty description

### Request

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{\"name\":\"Course Without Description\",\"description\":\"   \",\"target_date\":\"2027-10-10\",\"status\":\"Not Started\"}"
```

### Expected response

HTTP status:

```text
400 BAD REQUEST
```

Expected JSON:

```json
{
  "error": "description is required and must be a non-empty string."
}
```

---

# PUT Error Tests

## 17. Update with an invalid status

### Request

```cmd
curl -i -X PUT http://127.0.0.1:5000/api/courses/1 -H "Content-Type: application/json" -d "{\"status\":\"Finished\"}"
```

### Expected response

HTTP status:

```text
400 BAD REQUEST
```

Expected JSON:

```json
{
  "error": "status must be one of: Completed, In Progress, Not Started."
}
```

---

## 18. Update with an invalid target date format

### Request

```cmd
curl -i -X PUT http://127.0.0.1:5000/api/courses/1 -H "Content-Type: application/json" -d "{\"target_date\":\"December 31, 2027\"}"
```

### Expected response

HTTP status:

```text
400 BAD REQUEST
```

Expected JSON:

```json
{
  "error": "target_date must use YYYY-MM-DD format."
}
```

---

## 19. Update with an invalid calendar date

### Request

```cmd
curl -i -X PUT http://127.0.0.1:5000/api/courses/1 -H "Content-Type: application/json" -d "{\"target_date\":\"2027-04-31\"}"
```

### Expected response

HTTP status:

```text
400 BAD REQUEST
```

Expected JSON:

```json
{
  "error": "target_date must be a valid calendar date."
}
```

---

## 20. Update with an empty JSON object

### Request

```cmd
curl -i -X PUT http://127.0.0.1:5000/api/courses/1 -H "Content-Type: application/json" -d "{}"
```

### Expected response

HTTP status:

```text
400 BAD REQUEST
```

Expected JSON:

```json
{
  "error": "Request body must contain valid, non-empty JSON."
}
```

---

## 21. Update with invalid JSON

### Request

```cmd
curl -i -X PUT http://127.0.0.1:5000/api/courses/1 -H "Content-Type: application/json" -d "{invalid json}"
```

### Expected response

HTTP status:

```text
400 BAD REQUEST
```

Expected JSON:

```json
{
  "error": "Request body must contain valid, non-empty JSON."
}
```

---

## 22. Attempt to change the course ID

### Request

```cmd
curl -i -X PUT http://127.0.0.1:5000/api/courses/1 -H "Content-Type: application/json" -d "{\"id\":99,\"status\":\"Completed\"}"
```

### Expected response

HTTP status:

```text
400 BAD REQUEST
```

Expected JSON:

```json
{
  "error": "id and created_at cannot be changed."
}
```

---

## 23. Attempt to change created_at

### Request

```cmd
curl -i -X PUT http://127.0.0.1:5000/api/courses/1 -H "Content-Type: application/json" -d "{\"created_at\":\"2027-01-01T00:00:00+00:00\"}"
```

### Expected response

HTTP status:

```text
400 BAD REQUEST
```

Expected JSON:

```json
{
  "error": "id and created_at cannot be changed."
}
```

---

# Course Not Found Tests

Use a high course ID such as `99999`, assuming it does not exist.

## 24. Get a missing course

### Request

```cmd
curl -i -X GET http://127.0.0.1:5000/api/courses/99999
```

### Expected response

HTTP status:

```text
404 NOT FOUND
```

Expected JSON:

```json
{
  "error": "Course not found."
}
```

---

## 25. Update a missing course

### Request

```cmd
curl -i -X PUT http://127.0.0.1:5000/api/courses/99999 -H "Content-Type: application/json" -d "{\"status\":\"Completed\"}"
```

### Expected response

HTTP status:

```text
404 NOT FOUND
```

Expected JSON:

```json
{
  "error": "Course not found."
}
```

---

## 26. Delete a missing course

### Request

```cmd
curl -i -X DELETE http://127.0.0.1:5000/api/courses/99999
```

### Expected response

HTTP status:

```text
404 NOT FOUND
```

Expected JSON:

```json
{
  "error": "Course not found."
}
```

---

# File Error Tests

The application automatically creates `courses.json` if it does not exist. It does not overwrite an existing corrupted file.

## 27. Test a corrupted courses.json file

> Run this test only after completing the normal tests. It intentionally replaces the contents of `courses.json` with invalid JSON.

### Corrupt the file

```cmd
echo {invalid json>courses.json
```

### Try to read courses

```cmd
curl -i -X GET http://127.0.0.1:5000/api/courses
```

### Expected response

HTTP status:

```text
500 INTERNAL SERVER ERROR
```

Expected JSON:

```json
{
  "error": "Unable to read courses.json."
}
```

The application will not replace the corrupted file automatically.

---

## 28. Restore courses.json after the corruption test

To restore the file manually in Windows CMD:

```cmd
echo []>courses.json
```

Then verify that the API works again:

```cmd
curl -i -X GET http://127.0.0.1:5000/api/courses
```

Expected response:

```text
200 OK
```

```json
[]
```

---

## 29. Test the automatic file creation

1. Stop the Flask application.
2. Delete `courses.json`:

```cmd
del courses.json
```

3. Start the application again:

```cmd
python app.py
```

4. Request all courses:

```cmd
curl -i -X GET http://127.0.0.1:5000/api/courses
```

Expected response:

```text
200 OK
```

```json
[]
```

A new `courses.json` file should now exist containing:

```json
[]
```

---

# Optional Endpoint Error Test

## 30. Request an invalid endpoint

### Request

```cmd
curl -i -X GET http://127.0.0.1:5000/api/invalid
```

### Expected response

HTTP status:

```text
404 NOT FOUND
```

Expected JSON:

```json
{
  "error": "Endpoint not found."
}
```

---

# Recommended Test Order

For beginners, run the tests in this order:

1. Create course 1
2. Create course 2
3. Get all courses
4. Get course 1
5. Update course 1
6. Partially update course 2
7. Delete course 2
8. Confirm course 2 was deleted
9. Run the validation error tests
10. Run the missing-course tests
11. Run the corrupted-file test last