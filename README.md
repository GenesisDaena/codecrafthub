# CodeCraftHub API

CodeCraftHub is a beginner-friendly REST API for managing courses.

The application is built with **Python** and **Flask**. It stores course information in a local JSON file named `courses.json`, so no database server is required.

You can use the API to:

- Create courses
- View all courses
- View one course
- Update course information
- Delete courses

---

## Project Features

- Flask REST API
- Complete CRUD operations:
  - **Create** courses
  - **Read** courses
  - **Update** courses
  - **Delete** courses
- JSON file storage using `courses.json`
- Automatically creates `courses.json` if it does not exist
- Automatically generates course IDs starting from `1`
- Automatically records a `created_at` timestamp
- Validates required fields
- Validates course status values
- Validates `target_date` using the `YYYY-MM-DD` format
- Handles missing courses with a `404` response
- Returns `400` responses for invalid request data
- Returns `500` responses when `courses.json` cannot be read or written
- Does not overwrite an existing corrupted `courses.json` file
- Returns JSON responses for API errors

---

## Technologies Used

- Python
- Flask
- JSON
- Windows Command Prompt
- `curl` for testing API requests

---

## Requirements

You need the following installed:

- Python 3.8 or newer
- `pip`
- Windows Command Prompt
- `curl`

Recent versions of Windows include `curl` by default.

To check whether Python is installed, open **Command Prompt** and run:

```cmd
python --version
```

Example output:

```text
Python 3.12.0
```

To check whether `pip` is installed:

```cmd
pip --version
```

---

## Project Files

The project contains the following files:

```text
CodeCraftHub/
│
├── app.py
├── requirements.txt
├── README.md
└── courses.json
```

### `app.py`

This is the main Flask application. It contains:

- API routes
- Course validation
- JSON file reading and writing
- Error handling
- Automatic ID and timestamp generation

### `requirements.txt`

This file lists the Python packages required by the application.

### `README.md`

This documentation file explains how to install, run, and test the API.

### `courses.json`

This file stores course data.

The application creates this file automatically if it does not exist. It initially contains:

```json
[]
```

Do not manually replace a corrupted `courses.json` file while the application is running. The application detects invalid JSON and returns an error instead of overwriting the file.

---

## Installation

Follow these steps in Windows Command Prompt.

### Step 1: Create or open the project folder

For example:

```cmd
mkdir CodeCraftHub
cd CodeCraftHub
```

If the project already exists, navigate to its folder instead:

```cmd
cd C:\path\to\CodeCraftHub
```

You should be in the folder that contains `app.py`.

Check the files in the folder:

```cmd
dir
```

You should eventually see files such as:

```text
app.py
requirements.txt
README.md
```

---

### Step 2: Create a Python virtual environment

A virtual environment keeps this project's packages separate from other Python projects.

Run:

```cmd
python -m venv venv
```

---

### Step 3: Activate the virtual environment

Run:

```cmd
venv\Scripts\activate
```

After activation, your command prompt should look similar to this:

```text
(venv) C:\path\to\CodeCraftHub>
```

---

### Step 4: Install the dependencies

Run:

```cmd
pip install -r requirements.txt
```

---

## `requirements.txt`

The `requirements.txt` file should contain:

```text
Flask
```

You can create or replace the file from Windows CMD with:

```cmd
echo Flask>requirements.txt
```

Then install Flask:

```cmd
pip install -r requirements.txt
```

---

## Running the Application

Make sure the virtual environment is activated:

```cmd
venv\Scripts\activate
```

Start the application:

```cmd
python app.py
```

The Flask development server should start at:

```text
http://127.0.0.1:5000
```

You should see output similar to:

```text
* Running on http://127.0.0.1:5000
```

Keep this Command Prompt window open while testing the API.

Open a second Command Prompt window for running `curl` commands.

---

## Stopping the Application

To stop the Flask server, click the Command Prompt window running Flask and press:

```text
CTRL+C
```

---

# Course Data Format

Each course contains the following fields:

| Field | Description |
|---|---|
| `id` | Automatically generated integer beginning at `1` |
| `name` | Required course name |
| `description` | Required course description |
| `target_date` | Required date in `YYYY-MM-DD` format |
| `status` | Required status value |
| `created_at` | Automatically generated timestamp |

The allowed status values are:

```text
Not Started
In Progress
Completed
```

Example course:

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

The actual `created_at` value is generated by the application and will be different.

---

# API Documentation

The base URL for the API is:

```text
http://127.0.0.1:5000
```

All commands below are written for **Windows Command Prompt**.

## 1. Create a Course

Creates a new course.

### Endpoint

```text
POST /api/courses
```

### Full URL

```text
http://127.0.0.1:5000/api/courses
```

### Required JSON fields

- `name`
- `description`
- `target_date`
- `status`

### Example request

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{\"name\":\"Python Flask Fundamentals\",\"description\":\"Learn how to build REST APIs with Flask.\",\"target_date\":\"2027-06-15\",\"status\":\"Not Started\"}"
```

### Successful response

Status:

```text
201 CREATED
```

Example response:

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

The application automatically generates:

- `id`
- `created_at`

---

## 2. Get All Courses

Returns every course stored in `courses.json`.

### Endpoint

```text
GET /api/courses
```

### Example request

```cmd
curl -i -X GET http://127.0.0.1:5000/api/courses
```

### Successful response

Status:

```text
200 OK
```

Example response:

```json
[
  {
    "id": 1,
    "name": "Python Flask Fundamentals",
    "description": "Learn how to build REST APIs with Flask.",
    "target_date": "2027-06-15",
    "status": "Not Started",
    "created_at": "2026-12-13T12:00:00+00:00"
  }
]
```

If there are no courses, the response is:

```json
[]
```

---

## 3. Get One Course

Returns one course by its ID.

### Endpoint

```text
GET /api/courses/<id>
```

### Example request

```cmd
curl -i -X GET http://127.0.0.1:5000/api/courses/1
```

### Successful response

Status:

```text
200 OK
```

Example response:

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

## 4. Update a Course

Updates an existing course.

### Endpoint

```text
PUT /api/courses/<id>
```

The application supports partial updates. This means you can send one field or several fields.

Editable fields are:

- `name`
- `description`
- `target_date`
- `status`

The following fields cannot be changed:

- `id`
- `created_at`

### Example: Update all editable fields

```cmd
curl -i -X PUT http://127.0.0.1:5000/api/courses/1 -H "Content-Type: application/json" -d "{\"name\":\"Advanced Python Flask\",\"description\":\"Build and test production-ready Flask APIs.\",\"target_date\":\"2027-07-30\",\"status\":\"In Progress\"}"
```

### Successful response

Status:

```text
200 OK
```

Example response:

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

### Example: Update only the status

```cmd
curl -i -X PUT http://127.0.0.1:5000/api/courses/1 -H "Content-Type: application/json" -d "{\"status\":\"Completed\"}"
```

### Successful response

Status:

```text
200 OK
```

The other course fields remain unchanged.

---

## 5. Delete a Course

Deletes a course by its ID.

### Endpoint

```text
DELETE /api/courses/<id>
```

### Example request

```cmd
curl -i -X DELETE http://127.0.0.1:5000/api/courses/1
```

### Successful response

Status:

```text
200 OK
```

Example response:

```json
{
  "message": "Course deleted successfully.",
  "course": {
    "id": 1,
    "name": "Python Flask Fundamentals",
    "description": "Learn how to build REST APIs with Flask.",
    "target_date": "2027-06-15",
    "status": "Not Started",
    "created_at": "2026-12-13T12:00:00+00:00"
  }
}
```

---

# Error Responses

## Missing required fields

A `POST` request must include:

- `name`
- `description`
- `target_date`
- `status`

### Request

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{\"name\":\"Incomplete Course\"}"
```

### Response

Status:

```text
400 BAD REQUEST
```

```json
{
  "error": "Missing required field(s): description, target_date, status."
}
```

---

## Empty JSON body

### Request

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{}"
```

### Response

Status:

```text
400 BAD REQUEST
```

```json
{
  "error": "Request body must contain valid, non-empty JSON."
}
```

---

## Invalid JSON

### Request

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{invalid json}"
```

### Response

Status:

```text
400 BAD REQUEST
```

```json
{
  "error": "Request body must contain valid, non-empty JSON."
}
```

---

## Invalid status

The status must be exactly one of:

```text
Not Started
In Progress
Completed
```

### Request

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{\"name\":\"Invalid Status Course\",\"description\":\"This course uses an invalid status.\",\"target_date\":\"2027-09-01\",\"status\":\"Pending\"}"
```

### Response

Status:

```text
400 BAD REQUEST
```

```json
{
  "error": "status must be one of: Completed, In Progress, Not Started."
}
```

---

## Invalid target date format

The date must use the format `YYYY-MM-DD`.

### Request

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{\"name\":\"Invalid Date Course\",\"description\":\"This course uses the wrong date format.\",\"target_date\":\"06/15/2027\",\"status\":\"Not Started\"}"
```

### Response

Status:

```text
400 BAD REQUEST
```

```json
{
  "error": "target_date must use YYYY-MM-DD format."
}
```

---

## Invalid calendar date

A date can have the correct format but still be invalid.

### Request

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{\"name\":\"Invalid Calendar Date\",\"description\":\"This course uses a date that does not exist.\",\"target_date\":\"2027-02-30\",\"status\":\"Not Started\"}"
```

### Response

Status:

```text
400 BAD REQUEST
```

```json
{
  "error": "target_date must be a valid calendar date."
}
```

---

## Course not found

### Request

```cmd
curl -i -X GET http://127.0.0.1:5000/api/courses/99999
```

### Response

Status:

```text
404 NOT FOUND
```

```json
{
  "error": "Course not found."
}
```

The same `404` response is returned when trying to update or delete a course that does not exist.

---

## Attempt to change generated fields

### Request

```cmd
curl -i -X PUT http://127.0.0.1:5000/api/courses/1 -H "Content-Type: application/json" -d "{\"id\":99}"
```

### Response

Status:

```text
400 BAD REQUEST
```

```json
{
  "error": "id and created_at cannot be changed."
}
```

---

## File read or write errors

If `courses.json` cannot be read or written, the API returns a `500` response.

For example, if the JSON file is corrupted, this request:

```cmd
curl -i -X GET http://127.0.0.1:5000/api/courses
```

returns:

```text
500 INTERNAL SERVER ERROR
```

```json
{
  "error": "Unable to read courses.json."
}
```

The application does not overwrite a corrupted existing file.

---

# Testing the API

## Basic testing sequence

With the Flask server running, open another Command Prompt window and run these commands in order.

### 1. Create a course

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{\"name\":\"Python Flask Fundamentals\",\"description\":\"Learn how to build REST APIs with Flask.\",\"target_date\":\"2027-06-15\",\"status\":\"Not Started\"}"
```

Expected status:

```text
201 CREATED
```

### 2. Get all courses

```cmd
curl -i -X GET http://127.0.0.1:5000/api/courses
```

Expected status:

```text
200 OK
```

### 3. Get course 1

```cmd
curl -i -X GET http://127.0.0.1:5000/api/courses/1
```

Expected status:

```text
200 OK
```

### 4. Update course 1

```cmd
curl -i -X PUT http://127.0.0.1:5000/api/courses/1 -H "Content-Type: application/json" -d "{\"status\":\"In Progress\",\"target_date\":\"2027-07-30\"}"
```

Expected status:

```text
200 OK
```

### 5. Delete course 1

```cmd
curl -i -X DELETE http://127.0.0.1:5000/api/courses/1
```

Expected status:

```text
200 OK
```

### 6. Confirm deletion

```cmd
curl -i -X GET http://127.0.0.1:5000/api/courses/1
```

Expected status:

```text
404 NOT FOUND
```

---

## Testing automatic file creation

The application creates `courses.json` automatically.

1. Stop the Flask application by pressing `CTRL+C`.
2. Delete the JSON file:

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

---

## Testing corrupted file handling

This test intentionally corrupts `courses.json`.

> Run this test only when you are comfortable restoring the file afterward.

### Step 1: Replace the file contents with invalid JSON

```cmd
echo {invalid json>courses.json
```

### Step 2: Request the courses

```cmd
curl -i -X GET http://127.0.0.1:5000/api/courses
```

Expected response:

```text
500 INTERNAL SERVER ERROR
```

```json
{
  "error": "Unable to read courses.json."
}
```

The application does not replace the corrupted file.

### Step 3: Restore the file

```cmd
echo []>courses.json
```

### Step 4: Verify the API works again

```cmd
curl -i -X GET http://127.0.0.1:5000/api/courses
```

Expected response:

```json
[]
```

---

# Troubleshooting

## `python` is not recognized

If Windows displays an error such as:

```text
'python' is not recognized as an internal or external command
```

Install Python from the official Python website and make sure to select:

```text
Add Python to PATH
```

Then close and reopen Command Prompt.

You can also try:

```cmd
py --version
```

If the `py` command works, use `py` instead of `python`, for example:

```cmd
py -m venv venv
py app.py
```

---

## Flask is not installed

If you see:

```text
ModuleNotFoundError: No module named 'flask'
```

Activate the virtual environment:

```cmd
venv\Scripts\activate
```

Then install the requirements:

```cmd
pip install -r requirements.txt
```

---

## The virtual environment will not activate

Make sure you are in the project folder:

```cmd
cd C:\path\to\CodeCraftHub
```

Then run:

```cmd
venv\Scripts\activate
```

If the virtual environment does not exist, create it again:

```cmd
python -m venv venv
```

---

## Port 5000 is already in use

The application runs on port `5000` by default.

If another program is using that port, Flask may fail to start. Close the other application using port `5000`, then run:

```cmd
python app.py
```

---

## `curl` is not recognized

Check whether curl is installed:

```cmd
curl --version
```

If Windows cannot find it, install a version of Windows that includes curl or install curl separately.

---

## The API returns `400 BAD REQUEST`

Check the following:

- The request includes the header:
  
  ```text
  Content-Type: application/json
  ```

- The JSON uses double quotes.
- All required fields are included in a `POST` request.
- The status is exactly one of:
  
  ```text
  Not Started
  In Progress
  Completed
  ```

- The date uses a future `YYYY-MM-DD` value.
- The JSON is not empty or malformed.

Example of a valid request:

```cmd
curl -i -X POST http://127.0.0.1:5000/api/courses -H "Content-Type: application/json" -d "{\"name\":\"REST API Design\",\"description\":\"Learn the fundamentals of REST API design.\",\"target_date\":\"2027-11-15\",\"status\":\"Not Started\"}"
```

---

## The API returns `404 Course not found`

Check the course ID in the URL.

For example:

```cmd
curl -i -X GET http://127.0.0.1:5000/api/courses/1
```

The course with ID `1` must exist in `courses.json`.

You can list all existing courses with:

```cmd
curl -i -X GET http://127.0.0.1:5000/api/courses
```

---

## The API returns a `500` file error

Check whether:

- `courses.json` exists in the same folder as `app.py`
- The file is valid JSON
- The file is not open or locked by another program
- The application has permission to read and write the folder

A valid empty `courses.json` file contains:

```json
[]
```

If the existing file is corrupted, the application intentionally does not overwrite it automatically.

---

## The browser shows an error when visiting the API

The API is designed to return JSON. You can visit a `GET` endpoint in a browser, such as:

```text
http://127.0.0.1:5000/api/courses
```

For `POST`, `PUT`, and `DELETE` requests, use `curl` from Command Prompt because browsers do not provide an easy way to send those HTTP methods with JSON request bodies.

---

# API Summary

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/api/courses` | Create a course |
| `GET` | `/api/courses` | Get all courses |
| `GET` | `/api/courses/<id>` | Get one course |
| `PUT` | `/api/courses/<id>` | Update a course |
| `DELETE` | `/api/courses/<id>` | Delete a course |

---

# Important Notes

- Course IDs are generated automatically.
- The first course receives ID `1`.
- Deleted IDs are not automatically reused.
- `created_at` is generated automatically and cannot be changed.
- `target_date` is validated on both `POST` and `PUT`.
- `status` is validated on both `POST` and `PUT`.
- Empty or invalid JSON bodies return `400`.
- Missing courses return `404`.
- File read and write failures return `500`.
- An existing corrupted `courses.json` file is never overwritten.
- The Flask development server is intended for learning and local testing, not production deployment.