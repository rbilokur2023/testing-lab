# Звіт до роботи

**Виконав:** Білокур Роман, група КН41

**Тема:** Покриття коду (code coverage) з `coverage.py` та `pytest-cov`

**Мета роботи:** навчитися вимірювати покриття коду тестами, читати звіти `coverage`, налаштовувати вимірювання через `.coveragerc` та розуміти межі цієї метрики.

## Виконання роботи

### Результати виконання завдань

1. Встановили `coverage`, `pytest`, `pytest-cov`.
2. Запустили тести лише для трикутника і побачили, які рядки та гілки `get_angles` не покриті.
3. Додали тести для квадрата, прямокутника, трикутника, а також для помилкових типів і значень.
4. Окремо виміряли покриття для `unittest` і для `pytest`.
5. Налаштували `.coveragerc` (`source = .`, `branch = true`, `omit` для тестів і `.venv`).
6. Позначили точку входу `if __name__ == "__main__"` через `# pragma: no cover` і порівняли результати.
7. Згенерували HTML- та XML-звіти.
8. Встановили поріг `--cov-fail-under=90` і додали перевірку в GitHub Actions.
9. Показали, що тест без `assert` збільшує покриття, але не знаходить помилку.

Код: [app.py](app.py), [test_app.py](test_app.py), [test_unittest.py](test_unittest.py), [.coveragerc](.coveragerc), [.github/workflows/coverage.yml](.github/workflows/coverage.yml)

### Команди встановлення та запуску

```
pip install coverage pytest pytest-cov
cd example/testing/03_coverage
pytest -v

coverage erase
coverage run -m unittest discover
coverage report -m

coverage erase
coverage run -m pytest
coverage report -m

pytest --cov=app --cov-branch --cov-report=term-missing -v
coverage html
coverage xml
pytest --cov=app --cov-branch --cov-fail-under=90
```

### Покриття до додавання тестів

У `test_app.py` був лише один тест для трикутника:

```python
def test_triangle_angles():
    assert Figure("трикутник", 10).get_angles == [60, 60, 60]
```

```
Name     Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------
app.py      26      9     12      6    61%   6, 8, 10, 16, 21, 23, 28-29, 33
----------------------------------------------------
TOTAL       26      9     12      6    61%
```

Які рядки були пропущені і чому:

| Рядки | Причина |
|---|---|
| 6, 8, 10 | жоден тест не передавав неправильний тип фігури, нечислову або недодатну довжину (гілки з `raise`) |
| 16 | не викликався `get_figure_length` |
| 21, 23 | у `get_angles` не виконувались гілки `квадрат` та `прямокутник` |
| 28-29 | не викликалась функція `main` |
| 33 | не виконувався блок `if __name__ == "__main__"` |

### Покриття після додавання тестів

Додано тести для квадрата, прямокутника, неправильних типів і довжин та `main()`.

**Окремий запуск `unittest`** (4 тести: три фігури та неправильний тип):

```
coverage erase
coverage run -m unittest discover
coverage report -m

Name     Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------
app.py      26      6     12      3    76%   8, 10, 16, 28-29, 33
----------------------------------------------------
TOTAL       26      6     12      3    76%
```

**Окремий запуск `pytest`** (21 тест у `test_app.py` та `test_unittest.py`):

```
coverage erase
coverage run -m pytest
coverage report -m

21 passed in 0.05s
Name     Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------
app.py      26      1     12      1    95%   33
----------------------------------------------------
TOTAL       26      1     12      1    95%
```

**Через `pytest-cov`:**

```
pytest --cov=app --cov-branch --cov-report=term-missing -v

================================ tests coverage ================================
Name     Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------
app.py      26      1     12      1    95%   33
----------------------------------------------------
TOTAL       26      1     12      1    95%
============================== 21 passed in 0.06s ==============================
```

**Порівняння:**

| Набір тестів | Покриття | Не покрито |
|---|---|---|
| тільки трикутник | 61% | 6, 8, 10, 16, 21, 23, 28-29, 33 |
| `unittest` | 76% | 8, 10, 16, 28-29, 33 |
| `pytest` | 95% | 33 |

`unittest` не перевіряє неправильні типи довжини, `get_figure_length` та `main`, тому його покриття нижче. Результати двох запусків не змішувались, бо перед кожним виконувався `coverage erase`.

### Налаштування `.coveragerc`

```ini
[run]
source = .
branch = true

[report]
omit =
    test_*.py
    */tests/*
    */__init__.py
    */.venv/*
```

- `source = .` означає аналіз Python-файлів поточної папки прикладу.
- `branch = true` вмикає перевірку переходів між гілками `if`. Завдяки цьому у звіті з'явились стовпці `Branch` і `BrPart`.
- `omit` прибирає зі звіту тести та службові файли. У звітах вище є лише `app.py`, тестових файлів немає.

Ті самі налаштування можна зберегти у `pyproject.toml` у секції `[tool.coverage.run]` та `[tool.coverage.report]` (разом з `fail_under = 80`).

### `pragma: no cover`

```python
if __name__ == "__main__":  # pragma: no cover
    main()
```

```
До:     app.py   26   1   12   1    95%   33
Після:  app.py   24   0   10   0   100%
```

Рядок точки входу виконується лише при прямому запуску скрипта (`python app.py`), а `pytest` імпортує модуль, тому умова ніколи не стає істинною. Це не частина тестованої поведінки. Логіка програми знаходиться у `main()`, і вона покрита окремим тестом `test_main_prints_triangle`. Позначка `pragma` змінила лише службовий рядок (число операторів зменшилось з 26 до 24 і гілок з 12 до 10), а покриття `get_angles` та перевірок у `Figure` лишилось повним. Тому відсоток не завищений штучно.

### Різниця між line coverage та branch coverage

**Line coverage** показує, чи виконувався рядок хоча б один раз. **Branch coverage** показує, чи пройшли тести кожен напрямок умови (`True` і `False`). Приклад: тест із `Figure("квадрат", 10)` виконає рядок `if length <= 0: raise ...` (line coverage), але гілка, де умова істинна і викидається помилка, лишиться непокритою, доки не додати тест із `length = 0`. Тому branch coverage суворіша, і в таблиці їй відповідають стовпці `Branch` та `BrPart`.

### HTML- і XML-звіти

```
coverage html   # Wrote HTML report to htmlcov/index.html
coverage xml    # Wrote XML report to coverage.xml
```

- **HTML** (`htmlcov/index.html`) призначений для людини: у браузері видно код з підсвіченими рядками (зелений покрито, червоний пропущено, жовтий частково покриті гілки).
- **XML** (`coverage.xml`, формат Cobertura) призначений для інструментів: CI-систем та сервісів аналізу покриття. Початок файлу:

```
<coverage version="7.18.0" lines-valid="24" lines-covered="24" line-rate="1"
          branches-valid="10" branches-covered="10" branch-rate="1" ...>
```

Обидва каталоги (`htmlcov/`, `coverage.xml`) додано до `.gitignore`, у репозиторій вони не комітяться.

### Поріг покриття та CI

Власний поріг: **90%**.

```
pytest --cov=app --cov-branch --cov-fail-under=90

TOTAL       24      0     10      0   100%
Required test coverage of 90% reached. Total coverage: 100.00%
21 passed in 0.06s
```

Для перевірки, що поріг справді працює, запустили лише `unittest`-тести:

```
pytest test_unittest.py --cov=app --cov-branch --cov-fail-under=90

TOTAL       24      5     10      2    79%
FAIL Required test coverage of 90% not reached. Total coverage: 79.41%
4 passed in 0.03s
```

Усі 4 тести пройшли, але команда завершилась з кодом `1`, оскільки покриття нижче порога. У CI це означає червоний статус. Workflow: [.github/workflows/coverage.yml](.github/workflows/coverage.yml). Він запускає ту саму команду, формує `coverage.xml` і завантажує його як артефакт. (Після пушу порівняйте результат у вкладці Actions з локальним.)

### Чого coverage не доводить

Навмисно внесли помилку: для квадрата `get_angles` повертає три кути замість чотирьох.

**Тест без `assert`:**

```python
def test_angles_no_assert():
    for name in Figure.FIGURES:
        Figure(name, 10).get_angles
```

```
1 passed in 0.01s
app.py      24      6     10      3    74%   6, 8, 10, 16, 28-29
```

Тест зелений, рядки `get_angles` виконані, а помилка не виявлена.

**Тест з перевіркою значення:**

```python
def test_square_angles():
    assert Figure("квадрат", 10).get_angles == [90, 90, 90, 90]
```

```
FAILED test_assert.py::test_square_angles - assert [90, 90, 90] == [90, 90, 9...
Right contains one more item: 90
```

Тепер тест гарантує не лише те, що код виконується, а й те, що результат правильний. 100% line coverage не означає відсутності помилок: coverage вимірює, які рядки виконались, а не чи перевірено результат. Помилка в логіці, пропущений `assert` або випадки, про які тести взагалі не знають, залишаться непоміченими.

### Що не комітимо

У `.gitignore` додано:

```
__pycache__/
.coverage
htmlcov/
.pytest_cache/
.venv/
coverage.xml
```

## Висновок

- **Що зроблено:** виміряно покриття коду тестами, порівняно `unittest` та `pytest`, налаштовано `.coveragerc`, `pragma: no cover`, HTML/XML-звіти та поріг покриття в CI.
- **Чи досягнуто мети:** так, покриття зросло з 61% до 100%, поріг 90% працює локально та в CI.
- **Нові знання:** `coverage run/report/erase/html/xml`, `--cov-branch`, `--cov-fail-under`, `.coveragerc`, `pragma: no cover`, різниця між line та branch coverage.
- **Чи вдалося відповісти на всі питання:** так.
- **Чи виконано всі завдання:** так, включно із завданнями 🔥.
- **Складності:** потрібно було не забути `coverage erase` між запусками, щоб результати `unittest` і `pytest` не змішувались.
- **Feedback:** формат зручний, особливо завдання про тест без `assert`.
- **Suggestions:** додати у завдання приклад `.coveragerc` з `exclude_lines` для `pyproject.toml`.
