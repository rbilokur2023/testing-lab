import json
import sqlite3

import pytest

from app import (
    create_app,
    export_tasks,
    fetch_tasks,
    init_db,
    load_exported_tasks,
)


@pytest.fixture
def db_path(tmp_path):
    return tmp_path / "test_tasks.db"


@pytest.fixture
def export_path(tmp_path):
    return tmp_path / "tasks.json"


@pytest.fixture
def client(db_path, export_path):
    app = create_app(db_path, export_path)
    app.config["TESTING"] = True
    return app.test_client()


def read_rows(db_path):
    with sqlite3.connect(db_path) as conn:
        return conn.execute("SELECT id, title FROM tasks ORDER BY id").fetchall()


# ---------- файли ----------
def test_export_tasks_writes_json(export_path):
    tasks = [{"id": 1, "title": "Вивчити pytest"}]
    export_tasks(tasks, export_path)
    assert export_path.exists()
    assert json.loads(export_path.read_text(encoding="utf-8")) == tasks


def test_export_empty_list(export_path):
    export_tasks([], export_path)
    assert load_exported_tasks(export_path) == []


def test_load_corrupted_json(export_path):
    export_path.write_text("{ це не json", encoding="utf-8")
    with pytest.raises(ValueError):
        load_exported_tasks(export_path)


# ---------- база даних ----------
def test_init_db_creates_table(db_path):
    init_db(db_path)
    with sqlite3.connect(db_path) as conn:
        tables = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()
    assert ("tasks",) in tables


def test_two_tasks_order_in_db(client, db_path):
    client.post("/tasks", json={"title": "Перше"})
    client.post("/tasks", json={"title": "Друге"})
    assert read_rows(db_path) == [(1, "Перше"), (2, "Друге")]


# ---------- вебзастосунок ----------
def test_list_tasks_empty(client):
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.get_json() == []


def test_create_task(client, db_path, export_path):
    response = client.post("/tasks", json={"title": "Вивчити pytest"})

    # HTTP
    assert response.status_code == 201
    assert response.get_json() == {"id": 1, "title": "Вивчити pytest"}
    # SQLite
    assert read_rows(db_path) == [(1, "Вивчити pytest")]
    # JSON-файл
    assert json.loads(export_path.read_text(encoding="utf-8")) == [
        {"id": 1, "title": "Вивчити pytest"}
    ]


def test_list_tasks_after_create(client):
    client.post("/tasks", json={"title": "Завдання"})
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.get_json() == [{"id": 1, "title": "Завдання"}]


def test_create_task_without_title(client, db_path, export_path):
    response = client.post("/tasks", json={})
    assert response.status_code == 400
    assert "error" in response.get_json()
    assert read_rows(db_path) == []
    assert not export_path.exists()


@pytest.mark.parametrize("title", ["", "   ", None, 123])
def test_create_task_invalid_title(client, title):
    assert client.post("/tasks", json={"title": title}).status_code == 400


def test_delete_task(client, db_path, export_path):
    client.post("/tasks", json={"title": "Залишити"})
    client.post("/tasks", json={"title": "Видалити"})

    response = client.delete("/tasks/2")

    assert response.status_code == 200
    assert response.get_json() == {"deleted": 2}
    assert read_rows(db_path) == [(1, "Залишити")]
    assert json.loads(export_path.read_text(encoding="utf-8")) == [
        {"id": 1, "title": "Залишити"}
    ]


def test_delete_missing_task(client):
    response = client.delete("/tasks/999")
    assert response.status_code == 404


def test_tmp_files_are_isolated(client, db_path, tmp_path):
    client.post("/tasks", json={"title": "x"})
    assert db_path.parent == tmp_path
    assert fetch_tasks(db_path) == [{"id": 1, "title": "x"}]
