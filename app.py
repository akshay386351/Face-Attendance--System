from flask import Flask
from flask_session import Session

from routes.auth import auth
from routes.students import students
from routes.attendance import attendance
from routes.history import history
from routes.export import export
from routes.pdf_export import pdf_export
from routes.aws_upload import aws_upload
from routes.capture import capture
from routes.train import train

app = Flask(__name__)

app.secret_key = "face_attendance_secret_key"

app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"

Session(app)

app.register_blueprint(auth)
app.register_blueprint(students)
app.register_blueprint(attendance)
app.register_blueprint(history)
app.register_blueprint(export)
app.register_blueprint(pdf_export)
app.register_blueprint(aws_upload)
app.register_blueprint(capture)
app.register_blueprint(train)

if __name__ == "__main__":
    app.run(debug=True)