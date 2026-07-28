from flask import Blueprint, render_template, request, redirect, session
from config import ADMIN_USERNAME, ADMIN_PASSWORD

auth = Blueprint("auth", __name__)

@auth.route("/")
def home():
    if "user" in session:
        return redirect("/dashboard")
    return render_template("login.html")


@auth.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]

    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        session["user"] = username
        return redirect("/dashboard")

    return render_template("login.html", error="Invalid Username or Password")


@auth.route("/logout")
def logout():
    session.clear()
    return redirect("/")