from flask import Blueprint, redirect, session, flash
import boto3
import os

from config import (
    AWS_ACCESS_KEY,
    AWS_SECRET_KEY,
    AWS_REGION,
    AWS_BUCKET_NAME,
)

aws_upload = Blueprint("aws_upload", __name__)

@aws_upload.route("/aws/upload")
def upload_to_s3():

    print("AWS Upload Route Called")

    if "user" not in session:
        print("User not logged in")
        return redirect("/")

    file_name = "attendance_report.pdf"

    print("Checking file:", file_name)

    if not os.path.exists(file_name):
        print("PDF not found")
        flash("Please generate the PDF report first.")
        return redirect("/dashboard")

    try:
        print("Connecting to AWS...")

        s3 = boto3.client(
            "s3",
            region_name=AWS_REGION,
            aws_access_key_id=AWS_ACCESS_KEY,
            aws_secret_access_key=AWS_SECRET_KEY,
        )

        print("Uploading...")

        s3.upload_file(
            file_name,
            AWS_BUCKET_NAME,
            file_name,
        )

        print("Upload Successful!")

        flash("Attendance report uploaded to AWS S3 successfully!")

    except Exception as e:
        print(e)
        flash(f"AWS Upload Failed: {e}")

    return redirect("/dashboard")