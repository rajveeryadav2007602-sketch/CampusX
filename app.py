from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import os
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or os.urandom(32)
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.environ.get("SESSION_COOKIE_SECURE", "false").lower() == "true",
)


# ==========================================================
# DATABASE
# ==========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "campusx.db")


def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


init_db()


# ==========================================================
# LOGIN CHECK
# ==========================================================

def login_required():
    return "student_email" in session


# ==========================================================
# HOME
# ==========================================================

@app.route("/")
def home():
    return render_template("index.html")


# ==========================================================
# LOGIN
# ==========================================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        email = email.strip().lower() if email else ""
        password = password.strip() if password else ""

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id, name, email, password FROM students WHERE email = ?",
            (email,)
        )

        student = cursor.fetchone()
        conn.close()

        if student:
            try:
                password_valid = check_password_hash(student[3], password)
            except ValueError:
                # Upgrade accounts created before password hashing was added.
                password_valid = student[3] == password
                if password_valid:
                    conn = sqlite3.connect(DATABASE)
                    conn.execute(
                        "UPDATE students SET password = ? WHERE id = ?",
                        (generate_password_hash(password), student[0])
                    )
                    conn.commit()
                    conn.close()

            if password_valid:
                session["student_email"] = student[2]
                session["student_name"] = student[1]

                return redirect(url_for("dashboard"))

        # TEST LOGIN
        if email == "test@student.com" and password == "12345":

            session["student_email"] = email
            session["student_name"] = "Test Student"

            return redirect(url_for("dashboard"))

        return """
        <h1>Login Failed ❌</h1>
        <p>Invalid email or password.</p>
        <a href="/login">Try Again</a>
        """

    return render_template("login.html")


# ==========================================================
# CREATE ACCOUNT
# ==========================================================

@app.route("/create-account", methods=["GET", "POST"])
def create_account():

    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")

        name = name.strip() if name else ""
        email = email.strip().lower() if email else ""
        password = password.strip() if password else ""

        if not name or not email or not password:

            return """
            <h1>Missing Information ❌</h1>
            <p>Please fill all fields.</p>
            <a href="/create-account">Go Back</a>
            """

        try:

            conn = sqlite3.connect(DATABASE)
            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO students (name, email, password)
                VALUES (?, ?, ?)
                """,
                (name, email, generate_password_hash(password))
            )

            conn.commit()
            conn.close()

            return redirect(url_for("login"))

        except sqlite3.IntegrityError:

            return """
            <h1>Account Already Exists ❌</h1>
            <p>This email is already registered.</p>
            <a href="/create-account">Try Another Email</a>
            """

        except Exception as e:

            return f"""
            <h1>Server Error ❌</h1>
            <p>{str(e)}</p>
            <a href="/create-account">Go Back</a>
            """

    return render_template("create_account.html")


# ==========================================================
# REGISTER
# ==========================================================

@app.route("/register", methods=["GET", "POST"])
def register():
    return redirect(url_for("create_account"))


# ==========================================================
# DASHBOARD
# ==========================================================

@app.route("/dashboard")
def dashboard():

    if not login_required():
        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        student_name=session["student_name"],
        student_email=session["student_email"]
    )


# ==========================================================
# STUDY HUB
# ==========================================================

@app.route("/study")
def study():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("study.html")


# ==========================================================
# NOTES MAIN PAGE
# ==========================================================

@app.route("/notes")
def notes():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("notes.html")


# ==========================================================
# IMPORTANT QUESTIONS MAIN PAGE
# ==========================================================

@app.route("/important-questions")
def important_questions():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("important_questions.html")


# ==========================================================
# ALL PROGRAMS
# ==========================================================

@app.route("/programs")
def programs():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("programs.html")


# ==========================================================
# COA
# ==========================================================

@app.route("/coa-notes")
def coa_notes():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("coa_notes.html")


@app.route("/coa-basic")
def coa_basic():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("coa_basic.html")


@app.route("/coa-questions")
def coa_questions():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("coa_questions.html")


# ==========================================================
# MATHEMATICS-II
# ==========================================================

@app.route("/maths-notes")
def maths_notes():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("maths_notes.html")


@app.route("/maths-questions")
def maths_questions():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("maths2_questions.html")


# ==========================================================
# CYBER SECURITY
# ==========================================================

@app.route("/cyber-notes")
def cyber_notes():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("cyber_notes.html")


@app.route("/cyber-questions")
def cyber_questions():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("cyber_questions.html")


# ==========================================================
# C PROGRAMMING
# ==========================================================

@app.route("/c-notes")
def c_notes():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("c_notes.html")


@app.route("/c-programs")
def c_programs():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("c_programs.html")


@app.route("/c-questions")
def c_questions():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("c_questions.html")


# ==========================================================
# PYTHON
# ==========================================================

@app.route("/python-notes")
def python_notes():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("python_notes.html")


@app.route("/python-programs")
def python_programs():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("python_programs.html")


@app.route("/python-questions")
def python_questions():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("python_questions.html")


# ==========================================================
# DIGITAL ELECTRONICS
# ==========================================================

@app.route("/digital-notes")
def digital_notes():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("digital_notes.html")


@app.route("/digital-circuits")
def digital_circuits():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("digital_circuits.html")


@app.route("/digital-questions")
def digital_questions():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("digital_questions.html")


# ==========================================================
# BOE309 — ELECTRONICS ENGINEERING
# ==========================================================

@app.route("/boe309-notes")
def boe309_notes():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("boe309_notes.html")


@app.route("/boe309-formulas")
def boe309_formulas():

    if not login_required():
        return redirect(url_for("login"))

    # Formula page
    return render_template("boe309_formulas.html")


@app.route("/boe309-questions")
def boe309_questions():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("boe309_questions.html")


# ==========================================================
# BAS301 — TECHNICAL COMMUNICATION
# ==========================================================

@app.route("/bas301-notes")
def bas301_notes():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("bas301_notes.html")


@app.route("/bas301-formulas")
def bas301_formulas():

    if not login_required():
        return redirect(url_for("login"))

    return render_template(
        "subject_resource.html",
        subject="Technical Communication",
        code="BAS301",
        resource="Formats"
    )


@app.route("/bas301-questions")
def bas301_questions():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("bas301_questions.html")


# ==========================================================
# BCS301 — DATA STRUCTURE
# ==========================================================

@app.route("/bcs301-notes")
def bcs301_notes():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("bcs301_notes.html")


@app.route("/bcs301-programs")
def bcs301_programs():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("bcs301_programs.html")


@app.route("/bcs301-formulas")
def bcs301_formulas():

    if not login_required():
        return redirect(url_for("login"))

    return render_template(
        "subject_resource.html",
        subject="Data Structure",
        code="BCS301",
        resource="Complexity"
    )


@app.route("/bcs301-questions")
def bcs301_questions():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("bcs301_questions.html")


# ==========================================================
# BCS303 — DISCRETE STRUCTURES
# ==========================================================

@app.route("/bcs303-notes")
def bcs303_notes():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("bcs303_notes.html")


@app.route("/bcs303-formulas")
def bcs303_formulas():

    if not login_required():
        return redirect(url_for("login"))

    return render_template(
        "subject_resource.html",
        subject="Discrete Structures & Theory of Logic",
        code="BCS303",
        resource="Formulas"
    )


@app.route("/bcs303-questions")
def bcs303_questions():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("bcs303_questions.html")


# ==========================================================
# OLD / OTHER PAGES
# ==========================================================

@app.route("/topic")
def topic():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("topic.html")


@app.route("/tasks")
def tasks():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("tasks.html")


@app.route("/events")
def events():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("events.html")


@app.route("/notifications")
def notifications():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("notifications.html")


# ==========================================================
# LOGOUT
# ==========================================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))


# ==========================================================
# RUN APPLICATION
# ==========================================================

if __name__ == "__main__":

    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )