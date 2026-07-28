from flask import Blueprint, send_file, session, redirect
from database.db import get_db_connection
from openpyxl import Workbook
from openpyxl.utils import get_column_letter

export = Blueprint("export", __name__)

@export.route("/export/excel")
def export_excel():

    if "user" not in session:
        return redirect("/")

    conn = get_db_connection()
    cursor = conn.cursor()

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

    rows = cursor.fetchall()

    wb = Workbook()
    ws = wb.active
    ws.title = "Attendance"

    headers = [
        "Name",
        "Roll Number",
        "Date",
        "Time",
        "Status"
    ]

    ws.append(headers)

    for row in rows:
        ws.append(row)

    # Auto-fit column widths
    for column in ws.columns:
        max_length = 0
        column_letter = get_column_letter(column[0].column)

        for cell in column:
            try:
                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))
            except Exception:
                pass

        ws.column_dimensions[column_letter].width = max_length + 5

    filename = "attendance_report.xlsx"
    wb.save(filename)

    cursor.close()
    conn.close()

    return send_file(filename, as_attachment=True)