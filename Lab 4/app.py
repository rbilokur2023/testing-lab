import json
import sqlite3
from pathlib import Path

from flask import Flask, jsonify, request


def get_connection(db_path):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path):
    with get_connection(db_path) as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS tasks ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "title TEXT NOT NULL)"
        )


def fetch_tasks(db_path):
    with get_connection(db_path) as conn:
        rows = conn.execute("SELECT id, title FROM tasks ORDER BY id").fetchall()
    return [dict(row) for row in rows]


def export_tasks(tasks, export_path):
    Path(export_path).write_text(
        json.dumps(tasks, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def load_exported_tasks(export_path):
    try:
        return json.loads(Path(export_path).read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise ValueError("Файл експорту пошкоджено") from error


def create_app(db_path, export_path):
    app = Flask(__name__)
    init_db(db_path)

    def sync_export():
        export_tasks(fetch_tasks(db_path), export_path)

    @app.get("/tasks")
    def list_tasks():
        return jsonify(fetch_tasks(db_path)), 200

    @app.post("/tasks")
    def create_task():
        data = request.get_json(silent=True) or {}
        title = data.get("title")
        if not isinstance(title, str) or not title.strip():
            return jsonify({"error": "Поле title обов'язкове"}), 400
        with get_connection(db_path) as conn:
            cursor = conn.execute("INSERT INTO tasks (title) VALUES (?)", (title.strip(),))
            task_id = cursor.lastrowid
        sync_export()
        return jsonify({"id": task_id, "title": title.strip()}), 201

    @app.delete("/tasks/<int:task_id>")
    def delete_task(task_id):
        with get_connection(db_path) as conn:
            cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        if cursor.rowcount == 0:
            return jsonify({"error": "Завдання не знайдено"}), 404
        sync_export()
        return jsonify({"deleted": task_id}), 200

    return app
