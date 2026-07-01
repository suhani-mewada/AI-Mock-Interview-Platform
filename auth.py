from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3

auth = Blueprint("auth", __name__)


def get_connection():
    return sqlite3.connect("interview.db")

@auth.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        print("Username:", username)
        print("Email:", email)

        hashed_password = generate_password_hash(password)

        conn = get_connection()
        cursor = conn.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO users(name,email,password)
                VALUES(?,?,?)
                """,
                (username, email, hashed_password)
            )

            conn.commit()

            print("User Registered Successfully!")
            print("Redirecting to login...")

            return redirect(url_for("auth.login"))
        except Exception as e:
            conn.rollback()
            return f"Registration Failed: {e}"
        finally:
            conn.close()

    return render_template("register.html")


@auth.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id, name, password FROM users WHERE email=?",
            (email,)
        )

        user = cursor.fetchone()

        conn.close()

        if user and check_password_hash(user[2], password):

            session["user_id"] = user[0]
            session["username"] = user[1]

            return redirect(url_for("home"))

        flash("Invalid Email or Password", "danger")

    return render_template("login.html")



@auth.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("auth.login"))

