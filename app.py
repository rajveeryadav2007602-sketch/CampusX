from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "campusx_secret_key"


# ==========================================================
# DATABASE PATH
# ==========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "campusx.db")


# ==========================================================
# DATABASE INITIALIZATION
# ==========================================================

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
            "SELECT * FROM students WHERE email = ? AND password = ?",
            (email, password)
        )

        student = cursor.fetchone()

        conn.close()

        if student:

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
                (name, email, password)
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
# ==========================================================
# OLD SUBJECT ROUTES
# ==========================================================
# ==========================================================


# -------------------- COA --------------------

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


# -------------------- C PROGRAMMING --------------------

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


# -------------------- PYTHON --------------------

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


# -------------------- DIGITAL ELECTRONICS --------------------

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


# -------------------- C QUESTIONS --------------------

@app.route("/c-questions")
def c_questions():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("c_questions.html")


# ==========================================================
# ==========================================================
# NEW SUBJECTS
# BOE309
# BAS301
# BCS301
# BCS303
# ==========================================================
# ==========================================================


# ==========================================================
# BOE309 - ELECTRONICS ENGINEERING
# ==========================================================

@app.route("/boe309-notes")
def boe309_notes():

    if not login_required():
        return redirect(url_for("login"))

    return render_template(
        "subject_resource.html",
        subject="Electronics Engineering",
        code="BOE309",
        resource="Notes"
    )


@app.route("/boe309-questions")
def boe309_questions():

    if not login_required():
        return redirect(url_for("login"))

    return render_template(
        "subject_resource.html",
        subject="Electronics Engineering",
        code="BOE309",
        resource="Important Questions"
    )


@app.route("/boe309-formulas")
def boe309_formulas():

    if not login_required():
        return redirect(url_for("login"))

    return render_template(
        "subject_resource.html",
        subject="Electronics Engineering",
        code="BOE309",
        resource="Formulas"
    )


# ==========================================================
# BAS301 - TECHNICAL COMMUNICATION
# ==========================================================

@app.route("/bas301-notes")
def bas301_notes():

    if not login_required():
        return redirect(url_for("login"))

    return render_template(
        "subject_resource.html",
        subject="Technical Communication",
        code="BAS301",
        resource="Notes"
    )


@app.route("/bas301-questions")
def bas301_questions():

    if not login_required():
        return redirect(url_for("login"))

    return render_template(
        "subject_resource.html",
        subject="Technical Communication",
        code="BAS301",
        resource="Important Questions"
    )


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


# ==========================================================
# BCS301 - DATA STRUCTURE
# ==========================================================

@app.route("/bcs301-notes")
def bcs301_notes():

    if not login_required():
        return redirect(url_for("login"))

    return render_template(
        "subject_resource.html",
        subject="Data Structure",
        code="BCS301",
        resource="Notes"
    )


@app.route("/bcs301-programs")
def bcs301_programs():

    if not login_required():
        return redirect(url_for("login"))

    return render_template(
        "subject_resource.html",
        subject="Data Structure",
        code="BCS301",
        resource="Programs"
    )


@app.route("/bcs301-questions")
def bcs301_questions():

    if not login_required():
        return redirect(url_for("login"))

    return render_template(
        "subject_resource.html",
        subject="Data Structure",
        code="BCS301",
        resource="Important Questions"
    )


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


# ==========================================================
# BCS303 - DISCRETE STRUCTURES & THEORY OF LOGIC
# ==========================================================

@app.route("/bcs303-notes")
def bcs303_notes():

    if not login_required():
        return redirect(url_for("login"))

    return render_template(
        "subject_resource.html",
        subject="Discrete Structures & Theory of Logic",
        code="BCS303",
        resource="Notes"
    )


@app.route("/bcs303-questions")
def bcs303_questions():

    if not login_required():
        return redirect(url_for("login"))

    return render_template(
        "subject_resource.html",
        subject="Discrete Structures & Theory of Logic",
        code="BCS303",
        resource="Important Questions"
    )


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


# ==========================================================
# OTHER EXISTING PAGES
# ==========================================================

@app.route("/maths-notes")
def maths_notes():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("maths_notes.html")


@app.route("/cyber-notes")
def cyber_notes():

    if not login_required():
        return redirect(url_for("login"))

    return render_template("cyber_notes.html")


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
    app.run(debug=True)