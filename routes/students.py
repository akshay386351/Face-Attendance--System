from flask import Blueprint, render_template, request, redirect, session, flash
from database.db import get_db_connection

students = Blueprint("students", __name__)


@students.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/")

    conn = get_db_connection()
    cursor = conn.cursor()

    # Total Students
    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]

    # Total Attendance Today
    cursor.execute("""
        SELECT COUNT(*)
        FROM attendance
        WHERE attendance_date = CURDATE()
    """)
    attendance_today = cursor.fetchone()[0]

    cursor.close()
    conn.close()

    return render_template(
        "dashboard.html",
        total_students=total_students,
        attendance_today=attendance_today
    )


@students.route("/register", methods=["GET", "POST"])
def register():

    if "user" not in session:
        return redirect("/")

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == "POST":

        name = request.form["name"]
        roll = request.form["roll"]
        branch = request.form["branch"]
        year = request.form["year"]

        try:

            cursor.execute("""
                INSERT INTO students
                (name, roll_number, branch, year, image_folder)
                VALUES (%s, %s, %s, %s, %s)
            """, (name, roll, branch, year, name))

            conn.commit()

            flash("Student Registered Successfully!")

        except Exception as e:

            flash(f"Error: {e}")

        return redirect("/register")

    # Fetch all registered students
    cursor.execute("""
        SELECT id, name, roll_number, branch, year
        FROM students
        ORDER BY id DESC
    """)

    student_list = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "register.html",
        students=student_list
    )