"""
Simple Flask REST API for managing courses.

The API stores course data in a local JSON file named courses.json.

Endpoints:
    POST   /api/courses
    GET    /api/courses
    GET    /api/courses/<id>
    PUT    /api/courses/<id>
    DELETE /api/courses/<id>
"""

import json
import os
import re
import tempfile
from datetime import datetime
from pathlib import Path

from flask import Flask, jsonify, request
from flask_cors import CORS


app = Flask(__name__)

CORS(app, origins=["http://localhost:5500", "http://127.0.0.1:5500"])

# Store courses.json in the same directory as this app.py file.
COURSES_FILE = Path(__file__).resolve().parent / "courses.json"

# Only these status values are allowed.
VALID_STATUSES = {
    "Not Started",
    "In Progress",
    "Completed",
}

# The target date must use exactly this format.
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def error_response(message, status_code):
    """Return a consistent JSON error response."""
    return jsonify({"error": message}), status_code


def ensure_courses_file():
    """
    Create courses.json if it does not already exist.

    Important:
    This function only creates a missing file. It never replaces an
    existing file, even if that file contains invalid or corrupted data.
    """
    if COURSES_FILE.exists():
        return

    try:
        # "x" mode creates the file only if it does not exist.
        # It will not overwrite an existing file.
        with COURSES_FILE.open("x", encoding="utf-8") as file:
            json.dump([], file, indent=4)
            file.write("\n")
    except FileExistsError:
        # Another process may have created the file between exists()
        # and open(). That is safe to ignore.
        pass


def validate_date(target_date):
    """
    Validate that target_date is a real date in YYYY-MM-DD format.

    Returns:
        None if valid, otherwise an error message.
    """
    if not isinstance(target_date, str):
        return "target_date must be a string in YYYY-MM-DD format."

    if not DATE_PATTERN.fullmatch(target_date):
        return "target_date must use YYYY-MM-DD format."

    try:
        # This catches invalid dates such as 2025-02-30.
        datetime.strptime(target_date, "%Y-%m-%d")
    except ValueError:
        return "target_date must be a valid calendar date."

    return None


def validate_course_fields(data, require_all=True):
    """
    Validate fields received from a client.

    Args:
        data: The JSON object received from the request.
        require_all: If True, all course fields must be present.
                     If False, only fields included in the request
                     are validated. This allows partial PUT updates.

    Returns:
        A string containing an error message, or None if valid.
    """
    required_fields = [
        "name",
        "description",
        "target_date",
        "status",
    ]

    if not isinstance(data, dict):
        return "Request body must be a JSON object."

    if require_all:
        missing_fields = [
            field for field in required_fields
            if field not in data
        ]

        if missing_fields:
            return (
                "Missing required field(s): "
                + ", ".join(missing_fields)
                + "."
            )

    # Validate fields only when they are present.
    if "name" in data:
        if not isinstance(data["name"], str) or not data["name"].strip():
            return "name is required and must be a non-empty string."

    if "description" in data:
        if (
            not isinstance(data["description"], str)
            or not data["description"].strip()
        ):
            return "description is required and must be a non-empty string."

    if "target_date" in data:
        date_error = validate_date(data["target_date"])
        if date_error:
            return date_error

    if "status" in data:
        if data["status"] not in VALID_STATUSES:
            return (
                "status must be one of: "
                + ", ".join(sorted(VALID_STATUSES))
                + "."
            )

    return None


def read_courses():
    """
    Read and validate courses.json.

    Returns:
        A list of courses.

    Raises:
        FileNotFoundError: If the file cannot be created or found.
        OSError: If the file cannot be read.
        ValueError: If the JSON is invalid or has an invalid structure.

    Existing corrupted files are never overwritten.
    """
    ensure_courses_file()

    try:
        with COURSES_FILE.open("r", encoding="utf-8") as file:
            courses = json.load(file)
    except json.JSONDecodeError as exc:
        raise ValueError(
            "courses.json contains invalid or corrupted JSON."
        ) from exc
    except OSError:
        # Let the caller return a 500 response.
        raise

    # The top-level JSON value must be a list.
    if not isinstance(courses, list):
        raise ValueError(
            "courses.json has an invalid structure. "
            "The top-level value must be a list."
        )

    # Validate existing records before allowing any modifications.
    # This prevents overwriting a corrupted courses.json file.
    ids_seen = set()

    for course in courses:
        if not isinstance(course, dict):
            raise ValueError(
                "courses.json contains an invalid course record."
            )

        required_fields = {
            "id",
            "name",
            "description",
            "target_date",
            "status",
            "created_at",
        }

        if not required_fields.issubset(course.keys()):
            raise ValueError(
                "courses.json contains a course with missing fields."
            )

        course_id = course["id"]

        # bool is technically an int in Python, so explicitly reject it.
        if (
            not isinstance(course_id, int)
            or isinstance(course_id, bool)
            or course_id < 1
        ):
            raise ValueError(
                "courses.json contains an invalid course ID."
            )

        if course_id in ids_seen:
            raise ValueError(
                "courses.json contains duplicate course IDs."
            )

        ids_seen.add(course_id)

        field_error = validate_course_fields(course, require_all=True)
        if field_error:
            raise ValueError(
                f"courses.json contains invalid course data: {field_error}"
            )

        if not isinstance(course["created_at"], str):
            raise ValueError(
                "courses.json contains an invalid created_at value."
            )

    return courses


def write_courses(courses):
    """
    Safely write courses to courses.json.

    The data is first written to a temporary file. Once writing succeeds,
    the temporary file replaces courses.json.

    This function is only called after read_courses() confirms that the
    existing file is valid. Therefore, a corrupted existing file is not
    overwritten.
    """
    temporary_path = None

    try:
        # Create the temporary file in the same directory so that os.replace
        # remains an atomic operation on most operating systems.
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=COURSES_FILE.parent,
            prefix="courses_",
            suffix=".tmp",
            delete=False,
        ) as temporary_file:
            temporary_path = temporary_file.name
            json.dump(courses, temporary_file, indent=4)
            temporary_file.write("\n")
            temporary_file.flush()
            os.fsync(temporary_file.fileno())

        # Replace the old valid file with the newly written valid file.
        os.replace(temporary_path, COURSES_FILE)

    except (OSError, TypeError, ValueError):
        # Remove the temporary file if something went wrong.
        if temporary_path and os.path.exists(temporary_path):
            try:
                os.remove(temporary_path)
            except OSError:
                pass

        # Re-raise so the route can return HTTP 500.
        raise


def get_json_body():
    """
    Read the request JSON body.

    Returns:
        A JSON object, or None if the body is empty or invalid.
    """
    # silent=True prevents Flask from raising its own HTML error page.
    body = request.get_json(silent=True)

    if not isinstance(body, dict) or not body:
        return None

    return body


def find_course(courses, course_id):
    """Find a course by ID, or return None if it does not exist."""
    for course in courses:
        if course["id"] == course_id:
            return course

    return None


@app.route("/api/courses", methods=["POST"])
def create_course():
    """Create a new course."""
    body = get_json_body()

    if body is None:
        return error_response(
            "Request body must contain valid, non-empty JSON.",
            400,
        )

    validation_error = validate_course_fields(body, require_all=True)
    if validation_error:
        return error_response(validation_error, 400)

    try:
        courses = read_courses()

        # IDs start at 1. If courses already exist, use the next highest ID.
        next_id = max(
            (course["id"] for course in courses),
            default=0,
        ) + 1

        new_course = {
            "id": next_id,
            "name": body["name"].strip(),
            "description": body["description"].strip(),
            "target_date": body["target_date"],
            "status": body["status"],
            "created_at": datetime.now().astimezone().isoformat(),
        }

        courses.append(new_course)
        write_courses(courses)

        return jsonify(new_course), 201

    except (OSError, ValueError):
        return error_response(
            "Unable to read or write courses.json.",
            500,
        )


@app.route("/api/courses", methods=["GET"])
def get_courses():
    """Return all courses."""
    try:
        courses = read_courses()
        return jsonify(courses), 200

    except (OSError, ValueError):
        return error_response(
            "Unable to read courses.json.",
            500,
        )


@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    """Return one course by ID."""
    try:
        courses = read_courses()
        course = find_course(courses, course_id)

        if course is None:
            return error_response("Course not found.", 404)

        return jsonify(course), 200

    except (OSError, ValueError):
        return error_response(
            "Unable to read courses.json.",
            500,
        )


@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    """
    Update an existing course.

    PUT accepts one or more editable fields. Fields not included in the
    request retain their existing values. The resulting course always
    remains complete and valid.
    """
    body = get_json_body()

    if body is None:
        return error_response(
            "Request body must contain valid, non-empty JSON.",
            400,
        )

    # Validate any fields supplied in the update.
    validation_error = validate_course_fields(
        body,
        require_all=False,
    )

    if validation_error:
        return error_response(validation_error, 400)

    # These fields are generated by the server and cannot be changed.
    protected_fields = {"id", "created_at"}

    if protected_fields.intersection(body.keys()):
        return error_response(
            "id and created_at cannot be changed.",
            400,
        )

    try:
        courses = read_courses()
        course = find_course(courses, course_id)

        if course is None:
            return error_response("Course not found.", 404)

        # Update only editable fields supplied by the client.
        editable_fields = {
            "name",
            "description",
            "target_date",
            "status",
        }

        for field in editable_fields:
            if field in body:
                value = body[field]

                if field in {"name", "description"}:
                    value = value.strip()

                course[field] = value

        # Write only after all validation has succeeded.
        write_courses(courses)

        return jsonify(course), 200

    except (OSError, ValueError):
        return error_response(
            "Unable to read or write courses.json.",
            500,
        )


@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    """Delete a course by ID."""
    try:
        courses = read_courses()
        course = find_course(courses, course_id)

        if course is None:
            return error_response("Course not found.", 404)

        courses.remove(course)
        write_courses(courses)

        return jsonify({
            "message": "Course deleted successfully.",
            "course": course,
        }), 200

    except (OSError, ValueError):
        return error_response(
            "Unable to read or write courses.json.",
            500,
        )


@app.errorhandler(404)
def handle_not_found(_error):
    """Return JSON instead of Flask's default HTML 404 response."""
    return error_response("Endpoint not found.", 404)


@app.errorhandler(405)
def handle_method_not_allowed(_error):
    """Return JSON for unsupported HTTP methods."""
    return error_response("HTTP method not allowed.", 405)


if __name__ == "__main__":
    # debug=True is convenient for development.
    # Disable debug mode in production.
    app.run(host="127.0.0.1", port=5000, debug=True)