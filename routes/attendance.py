from flask import Blueprint, redirect, flash, session
from face.recognize import recognize_face

attendance = Blueprint("attendance", __name__)

@attendance.route("/attendance/start")
def start_attendance():

    if "user" not in session:
        return redirect("/")

    try:
        recognize_face()
        flash("Attendance Process Completed!")

    except Exception as e:
        flash(f"Error: {e}")

    return redirect("/dashboard")