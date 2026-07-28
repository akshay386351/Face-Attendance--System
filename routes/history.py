from flask import Blueprint, render_template, session, redirect
from database.db import get_db_connection

history = Blueprint("history", __name__)

@history.route("/attendance/history")
def attendance_history():

    if "user" not in session:
        return redirect("/")

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
    SELECT
        s.name,
        s.roll_number,
        a.attendance_date,
        a.attendance_time,
        a.status
    FROM attendance a
    INNER JOIN students s
    ON a.student_id = s.id
    ORDER BY a.attendance_date DESC,
             a.attendance_time DESC
""")

    records = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("attendance_history.html", records=records)