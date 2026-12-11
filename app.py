
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

DATABASE = "tasks.db"


# Connect to database
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create database table
def create_table():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            category TEXT,
            deadline TEXT,
            completed INTEGER DEFAULT 0
        )
    """)

    conn.commit()
    conn.close()


# Homepage
@app.route("/")
def index():
    conn = get_db()

    tasks = conn.execute(
        "SELECT * FROM tasks ORDER BY id DESC"
    ).fetchall()

    total = len(tasks)
    completed = sum(task["completed"] for task in tasks)
    pending = total - completed

    conn.close()

    return render_template(
        "index.html",
        tasks=tasks,
        total=total,
        completed=completed,
        pending=pending
    )





# Dashboard page
@app.route("/dashboard")
def dashboard():
    conn = get_db()

    tasks = conn.execute(
        "SELECT * FROM tasks ORDER BY id DESC"
    ).fetchall()

    total = len(tasks)

    completed_tasks = [
        task for task in tasks if task["completed"] == 1
    ]

    pending_tasks = [
        task for task in tasks if task["completed"] == 0
    ]

    recent_tasks = tasks[:5]

    conn.close()

    return render_template(
        "dashboard.html",
        tasks=tasks,
        recent_tasks=recent_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks,
        total=total,
        completed=len(completed_tasks),
        pending=len(pending_tasks)
    )







# Add a task
@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title")
    category = request.form.get("category")
    deadline = request.form.get("deadline")

    if title and title.strip():
        conn = get_db()

        conn.execute(
            "INSERT INTO tasks (title, category, deadline) VALUES (?, ?, ?)",
            (title.strip(), category, deadline)
        )

        conn.commit()
        conn.close()

    return redirect(url_for("index"))


# Complete or uncomplete a task
@app.route("/complete/<int:task_id>")
def complete_task(task_id):
    conn = get_db()

    conn.execute("""
        UPDATE tasks
        SET completed = CASE
            WHEN completed = 0 THEN 1
            ELSE 0
        END
        WHERE id = ?
    """, (task_id,))

    conn.commit()
    conn.close()

    return redirect(url_for("index"))


# Delete a task
@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    conn = get_db()

    conn.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("index"))


# Edit a task
@app.route("/edit/<int:task_id>", methods=["POST"])
def edit_task(task_id):
    title = request.form.get("title")
    category = request.form.get("category")
    deadline = request.form.get("deadline")

    if title and title.strip():
        conn = get_db()

        conn.execute("""
            UPDATE tasks
            SET title = ?, category = ?, deadline = ?
            WHERE id = ?
        """, (title.strip(), category, deadline, task_id))

        conn.commit()
        conn.close()

    return redirect(url_for("index"))


if __name__ == "__main__":
    create_table()
    app.run(debug=True)
