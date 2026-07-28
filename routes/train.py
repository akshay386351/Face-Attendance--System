from flask import Blueprint, redirect, session, flash
from face.train import train_faces

train = Blueprint("train", __name__)


@train.route("/train")
def train_model():

    if "user" not in session:
        return redirect("/")

    try:

        train_faces()

        flash("AI Model Trained Successfully!")

    except Exception as e:

        flash(f"Training Failed: {e}")

    return redirect("/dashboard")