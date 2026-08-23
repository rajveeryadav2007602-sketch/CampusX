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


# IMPORTANT:
# Render/Gunicorn ke saath bhi database initialize hoga
init_db()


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
        if email == "Test@Student.com" and password == "12345":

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

        # Remove extra spaces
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

    if "student_email" not in session:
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

    if "student_email" not in session:
        return redirect(url_for("login"))

    return render_template("study.html")


# ==========================================================
# NOTES MAIN PAGE
# ==========================================================

@app.route("/notes")
def notes():

    if "student_email" not in session:
        return redirect(url_for("login"))

    return render_template("notes.html")


# ==========================================================
# COA NOTES
# ==========================================================

@app.route("/coa-notes")
def coa_notes():

    if "student_email" not in session:
        return redirect(url_for("login"))

    return render_template("coa_notes.html")


# ==========================================================
# COA BASIC COMPUTER
# ==========================================================

@app.route("/coa-basic")
def coa_basic():

    if "student_email" not in session:
        return redirect(url_for("login"))

    return render_template("coa_basic.html")


# ==========================================================
# C PROGRAMMING NOTES
# ==========================================================

@app.route("/c-notes")
def c_notes():

    if "student_email" not in session:
        return redirect(url_for("login"))

    return render_template("c_notes.html")


# ==========================================================
# MATHEMATICS-II NOTES
# ==========================================================

@app.route("/maths-notes")
def maths_notes():

    if "student_email" not in session:
        return redirect(url_for("login"))

    return render_template("maths_notes.html")


# ==========================================================
# CYBER SECURITY NOTES
# ==========================================================

@app.route("/cyber-notes")
def cyber_notes():

    if "student_email" not in session:
        return redirect(url_for("login"))

    return render_template("cyber_notes.html")


# ==========================================================
# PYTHON NOTES
# ==========================================================

@app.route("/python-notes")
def python_notes():

    if "student_email" not in session:
        return redirect(url_for("login"))

    return render_template("python_notes.html")


# ==========================================================
# DIGITAL ELECTRONICS NOTES
# ==========================================================

@app.route("/digital-notes")
def digital_notes():

    if "student_email" not in session:
        return redirect(url_for("login"))

    return render_template("digital_notes.html")


# ==========================================================
# TASKS
# ==========================================================

@app.route("/tasks")
def tasks():

    if "student_email" not in session:
        return redirect(url_for("login"))

    return render_template("tasks.html")


# ==========================================================
# EVENTS
# ==========================================================

@app.route("/events")
def events():

    if "student_email" not in session:
        return redirect(url_for("login"))

    return render_template("events.html")


# ==========================================================
# NOTIFICATIONS
# ==========================================================

@app.route("/notifications")
def notifications():

    if "student_email" not in session:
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
# LOCAL DEVELOPMENT
# ==========================================================

if __name__ == "__main__":
    app.run(debug=True)