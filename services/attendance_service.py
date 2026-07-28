from database.db import get_db_connection
from datetime import datetime


def mark_attendance(student_name):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Find student
    cursor.execute(
        "SELECT id FROM students WHERE name=%s",
        (student_name,)
    )

    student = cursor.fetchone()

    if not student:
        cursor.close()
        conn.close()
        return "Student Not Found"

    student_id = student["id"]

    today = datetime.now().date()

    cursor.execute("""
        SELECT *
        FROM attendance
        WHERE student_id=%s
        AND attendance_date=%s
    """, (student_id, today))

    already = cursor.fetchone()

    if already:
        cursor.close()
        conn.close()
        return "Already Marked"

    cursor.execute("""
        INSERT INTO attendance
        (student_id, attendance_date, attendance_time)
        VALUES (%s,%s,%s)
    """, (
        student_id,
        today,
        datetime.now().time()
    ))

    conn.commit()

    cursor.close()
    conn.close()

    return "Attendance Marked"