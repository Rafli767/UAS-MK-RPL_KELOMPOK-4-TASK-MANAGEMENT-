
import sqlite3
from pathlib import Path

DB_NAME = "tasks.db"


def init_db(db_path=DB_NAME):
    conn = sqlite3.connect(db_path)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            deadline TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Belum Selesai'
        )
    """)

    conn.commit()
    conn.close()


def add_task(title, description, deadline, db_path=DB_NAME):
    conn = sqlite3.connect(db_path)

    conn.execute(
        """
        INSERT INTO tasks (title, description, deadline)
        VALUES (?, ?, ?)
        """,
        (title, description, deadline)
    )

    conn.commit()
    conn.close()


def get_tasks(status_filter="Semua", db_path=DB_NAME):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row

    if status_filter == "Semua":
        rows = conn.execute(
            "SELECT * FROM tasks ORDER BY id DESC"
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT * FROM tasks WHERE status = ? ORDER BY id DESC",
            (status_filter,)
        ).fetchall()

    tasks = [dict(row) for row in rows]
    conn.close()

    return tasks


def update_task(
    task_id,
    title,
    description,
    deadline,
    status,
    db_path=DB_NAME
):
    conn = sqlite3.connect(db_path)

    conn.execute(
        """
        UPDATE tasks
        SET title = ?, description = ?, deadline = ?, status = ?
        WHERE id = ?
        """,
        (title, description, deadline, status, task_id)
    )

    conn.commit()
    conn.close()


def delete_task(task_id, db_path=DB_NAME):
    conn = sqlite3.connect(db_path)

    conn.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    conn.commit()
    conn.close()
