# Звіт до роботи

**Виконав:** Білокур Роман, група КН41

**Тема:** Інтеграційне тестування Flask-застосунку (HTTP, SQLite, JSON-файл)

**Мета роботи:** навчитися писати інтеграційні тести, які перевіряють спільну роботу вебмаршрутів, бази даних SQLite і файлової системи без mock-об'єктів, з тимчасовими ресурсами.

## Виконання роботи

### Результати виконання завдань

1. Встановили `flask` і `pytest`.
2. Ознайомилися із застосунком: `POST /tasks` зберігає завдання в SQLite і експортує список у JSON-файл, `GET /tasks` повертає список, `DELETE /tasks/<id>` видаляє запис.
3. Протестували файли: `export_tasks` на звичайному списку, порожньому списку та пошкодженому JSON.
4. Протестували базу: створення таблиці `tasks` та порядок двох завдань у SQLite.
5. Протестували вебзастосунок через `client` Flask: статуси `200`, `201`, `400`, `404` та вміст JSON-відповіді.
6. 🔥 Додали маршрут `DELETE /tasks/<int:task_id>` та тест, що перевіряє видалення з бази і з JSON-файла.

Код: [app.py](app.py), [test_app.py](test_app.py), [.gitignore](.gitignore)

### Команди встановлення та запуску

```
pip install flask pytest
cd example/testing/04_integration_testing
pytest -v
pytest test_app.py::test_create_task -v
```

### Результат запуску pytest -v

```
============================= test session starts ==============================
platform linux -- Python 3.12.3, pytest-9.2.0, pluggy-1.7.0 -- /usr/bin/python
cachedir: .pytest_cache
rootdir: example/testing/04_integration_testing
collecting ... collected 16 items

test_app.py::test_export_tasks_writes_json PASSED                        [  6%]
test_app.py::test_export_empty_list PASSED                               [ 12%]
test_app.py::test_load_corrupted_json PASSED                             [ 18%]
test_app.py::test_init_db_creates_table PASSED                           [ 25%]
test_app.py::test_two_tasks_order_in_db PASSED                           [ 31%]
test_app.py::test_list_tasks_empty PASSED                                [ 37%]
test_app.py::test_create_task PASSED                                     [ 43%]
test_app.py::test_list_tasks_after_create PASSED                         [ 50%]
test_app.py::test_create_task_without_title PASSED                       [ 56%]
test_app.py::test_create_task_invalid_title[] PASSED                     [ 62%]
test_app.py::test_create_task_invalid_title[   ] PASSED                  [ 68%]
test_app.py::test_create_task_invalid_title[None] PASSED                 [ 75%]
test_app.py::test_create_task_invalid_title[123] PASSED                  [ 81%]
test_app.py::test_delete_task PASSED                                     [ 87%]
test_app.py::test_delete_missing_task PASSED                             [ 93%]
test_app.py::test_tmp_files_are_isolated PASSED                          [100%]

============================== 16 passed in 0.17s ==============================
```

### Запуск одного тесту

```
pytest test_app.py::test_create_task -v

test_app.py::test_create_task PASSED                                     [100%]
============================== 1 passed in 0.09s ===============================
```

### Тимчасові ресурси

Усі тести використовують fixtures на основі `tmp_path`:

```python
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
```

Для кожного тесту `pytest` створює окрему тимчасову папку з власною базою та JSON-файлом, а після тесту ці файли видаляються автоматично. Робоча база даних не використовується, mock-об'єкти не застосовуються, тому тест працює з реальними SQLite і файловою системою. Сервер не запускається: `client` Flask викликає маршрути напряму.

### Які компоненти взаємодіють у кожному тесті

| Тест | Компоненти |
|---|---|
| `test_export_tasks_writes_json`, `test_export_empty_list` | `export_tasks` та файлова система (`tmp_path`) |
| `test_load_corrupted_json` | `load_exported_tasks`, файлова система та `json` (помилка розбору перетворюється на `ValueError`) |
| `test_init_db_creates_table` | `init_db` та SQLite |
| `test_two_tasks_order_in_db` | HTTP-маршрут `POST /tasks`, SQLite |
| `test_list_tasks_empty`, `test_list_tasks_after_create` | HTTP-маршрут `GET /tasks`, `fetch_tasks`, SQLite |
| `test_create_task` | HTTP-маршрут, валідація, SQLite, `export_tasks` та JSON-файл (повний сценарій) |
| `test_create_task_without_title`, `test_create_task_invalid_title` | HTTP-маршрут та валідація (база і файл не змінюються) |
| `test_delete_task` | HTTP-маршрут `DELETE`, SQLite, `export_tasks`, JSON-файл |
| `test_delete_missing_task` | HTTP-маршрут `DELETE` та SQLite (відповідь `404`) |
| `test_tmp_files_are_isolated` | fixtures `tmp_path`, SQLite, `fetch_tasks` |

### Перевірки HTTP-відповіді, SQLite та JSON-файла

Повний сценарій у `test_create_task`:

```python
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
```

Тест перевіряє не лише відповідь сервера, а й те, що дані фактично потрапили в таблицю `tasks` (окреме з'єднання `sqlite3`) та в експортований файл.

Інші перевірки:

- **`200`:** `GET /tasks` повертає `[]` для порожньої бази та список після створення; `DELETE` повертає `{"deleted": 2}`.
- **`201`:** `POST /tasks` з коректним `title`.
- **`400`:** `POST` без поля `title`, а також із порожнім рядком, пробілами, `None` та числом. База залишається порожньою, а JSON-файл не створюється.
- **`404`:** `DELETE /tasks/999` для неіснуючого запису.
- **Порядок у базі:** після двох `POST` таблиця містить `[(1, "Перше"), (2, "Друге")]`.
- **Видалення:** після `DELETE /tasks/2` у базі та в JSON-файлі лишається тільки перше завдання.
- **Порожній список:** `export_tasks([], path)` записує `[]`, який читається назад як порожній список.
- **Пошкоджений JSON:** файл зі вмістом `{ це не json` дає `ValueError`.

### Юніт-тест, інтеграційний тест, системний тест

- **Юніт-тест** перевіряє одну функцію ізольовано (наприклад, `export_tasks` з готовим списком, без Flask і бази).
- **Інтеграційний тест** перевіряє спільну роботу кількох компонентів: у `test_create_task` це маршрут, валідація, SQLite і файл.
- **Системний тест** перевіряє програму майже так, як її використовує кінцевий користувач (справжній запущений сервер, браузер або `curl`). У цій роботі такого тесту немає, бо сервер не запускається.

## Висновок

- **Що зроблено:** написано 16 інтеграційних тестів для Flask-застосунку з SQLite та JSON-експортом, додано маршрут `DELETE`.
- **Чи досягнуто мети:** так, усі тести проходять (`16 passed`), перевірено HTTP, базу та файл без mock-об'єктів.
- **Нові знання:** Flask `test_client`, `tmp_path` для тимчасових бази й файлів, перевірка стану SQLite окремим з'єднанням, різниця між юніт-, інтеграційним і системним тестом.
- **Чи вдалося відповісти на всі питання:** так.
- **Чи виконано всі завдання:** так, включно із завданнями ⭐ та 🔥.
- **Складності:** потрібно було продумати, що перевіряти після помилкового запиту (`400`): база порожня і JSON-файл не створюється.
- **Feedback:** формат зручний, особливо перевірка одного сценарію одразу в трьох місцях.
- **Suggestions:** додати приклад системного тесту із запущеним сервером.
