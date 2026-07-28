from flask import Blueprint, send_file, session, redirect
from database.db import get_db_connection
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors

pdf_export = Blueprint("pdf_export", __name__)

@pdf_export.route("/export/pdf")
def export_pdf():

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

    filename = "attendance_report.pdf"

    pdf = SimpleDocTemplate(filename)

    data = [
        ["Name", "Roll Number", "Date", "Time", "Status"]
    ]

    for row in rows:
        data.append(list(row))

    table = Table(data)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("BACKGROUND", (0, 1), (-1, -1), colors.beige),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 10),
    ]))

    pdf.build([table])

    cursor.close()
    conn.close()

    return send_file(filename, as_attachment=True)