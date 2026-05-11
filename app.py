from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


# Create Database Table
def init_db():

    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            roll_number TEXT,
            department TEXT,
            email TEXT,
            phone TEXT,
            marks TEXT
        )
    ''')

    conn.commit()
    conn.close()


init_db()


# Home Page
@app.route("/")
def index():

    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    conn.close()

    return render_template("index.html", students=students)


# Add Student
@app.route("/add", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        name = request.form["name"]
        roll_number = request.form["roll_number"]
        department = request.form["department"]
        email = request.form["email"]
        phone = request.form["phone"]
        marks = request.form["marks"]

        conn = sqlite3.connect("database.db")

        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO students
            (name, roll_number, department, email, phone, marks)

            VALUES (?, ?, ?, ?, ?, ?)
        ''', (name, roll_number, department, email, phone, marks))

        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("add_student.html")


# Delete Student
@app.route("/delete/<int:id>")
def delete_student(id):

    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


# Edit Student
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):

    conn = sqlite3.connect("database.db")

    cursor = conn.cursor()

    if request.method == "POST":

        name = request.form["name"]
        roll_number = request.form["roll_number"]
        department = request.form["department"]
        email = request.form["email"]
        phone = request.form["phone"]
        marks = request.form["marks"]

        cursor.execute('''
            UPDATE students

            SET
            name=?,
            roll_number=?,
            department=?,
            email=?,
            phone=?,
            marks=?

            WHERE id=?
        ''', (
            name,
            roll_number,
            department,
            email,
            phone,
            marks,
            id
        ))

        conn.commit()
        conn.close()

        return redirect("/")

    cursor.execute(
        "SELECT * FROM students WHERE id=?",
        (id,)
    )

    student = cursor.fetchone()

    conn.close()

    return render_template(
        "edit_student.html",
        student=student
    )


if __name__ == "__main__":
    app.run(debug=True)