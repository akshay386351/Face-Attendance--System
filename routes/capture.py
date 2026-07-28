from flask import Blueprint, redirect, session, flash
from database.db import get_db_connection
from face.capture import capture_faces

capture = Blueprint("capture", __name__)


@capture.route("/capture/<int:student_id>")
def capture_student(student_id):

    if "user" not in session:
        return redirect("/")

    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT name FROM students WHERE id = %s",
            (student_id,)
        )

        student = cursor.fetchone()

        cursor.close()
        conn.close()

        if not student:
            flash("Student not found.")
            return redirect("/register")

        capture_faces(student["name"])

        flash(f"Face captured successfully for {student['name']}!")

    except Exception as e:
        flash(f"Capture Failed: {e}")

    return redirect("/register")