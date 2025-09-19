from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Initialize database
def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS employees
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                 name TEXT NOT NULL,
                 email TEXT NOT NULL,
                 job TEXT NOT NULL,
                 salary REAL NOT NULL)''')
    conn.commit()
    conn.close()

init_db()

# Home Page - List Employees
@app.route('/')
def index():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("SELECT * FROM employees")
    employees = c.fetchall()
    conn.close()
    return render_template("index.html", employees=employees)

# Add Employee
@app.route('/add', methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        job = request.form["job"]
        salary = request.form["salary"]

        conn = sqlite3.connect("database.db")
        c = conn.cursor()
        c.execute("INSERT INTO employees (name,email,job,salary) VALUES (?,?,?,?)",
                  (name,email,job,salary))
        conn.commit()
        conn.close()
        return redirect(url_for("index"))
    return render_template("add.html")

# Update Employee
@app.route('/update/<int:id>', methods=["GET", "POST"])
def update(id):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("SELECT * FROM employees WHERE id=?", (id,))
    employee = c.fetchone()
    conn.close()

    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        job = request.form["job"]
        salary = request.form["salary"]

        conn = sqlite3.connect("database.db")
        c = conn.cursor()
        c.execute("UPDATE employees SET name=?, email=?, job=?, salary=? WHERE id=?",
                  (name,email,job,salary,id))
        conn.commit()
        conn.close()
        return redirect(url_for("index"))

    return render_template("update.html", employee=employee)

# Delete Employee
@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("DELETE FROM employees WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
