# Звіт до роботи

**Виконав:** Білокур Роман, група КН41

**Тема:** Тестування з бібліотекою pytest

**Мета роботи:** навчитися писати тести з `pytest`, використовувати параметризацію, fixtures та маркери.

## Виконання роботи

### Результати виконання завдань

1. Встановили `pytest`.
2. Додали параметризований тест для всіх дозволених фігур.
3. Створили fixture з фігурою довжиною 10 і перевірили її властивості.
4. Додали тести для неправильних типів і значень довжини.
5. Додали маркер `unit` до двох тестів і запустили лише їх.
6. Створили fixture зі `scope="module"` та використали її у двох тестах.
7. Навмисно зламали тест і запустили `pytest -x --tb=short`.

Код: [app.py](app.py), [test_app.py](test_app.py), [conftest.py](conftest.py), [pyproject.toml](pyproject.toml)

### Команди встановлення та запуску

```bash
pip install pytest
cd example/testing/02_pytest
pytest -v
pytest -m unit -v
```

### Результат запуску pytest -v

```
============================= test session starts ==============================
platform linux -- Python 3.12.3, pytest-9.2.0, pluggy-1.7.0 -- /usr/bin/python
rootdir: example/testing/02_pytest
configfile: pyproject.toml
plugins: platformdirs-4.13.0
collecting ... collected 15 items

test_app.py::test_triangle_type PASSED                                   [  6%]
test_app.py::test_figure_fixture PASSED                                  [ 13%]
test_app.py::test_allowed_figure[\u043a\u0432\u0430\u0434\u0440\u0430\u0442] PASSED [ 20%]
test_app.py::test_allowed_figure[\u043f\u0440\u044f\u043c\u043e\u043a\u0443\u0442\u043d\u0438\u043a] PASSED [ 26%]
test_app.py::test_allowed_figure[\u0442\u0440\u0438\u043a\u0443\u0442\u043d\u0438\u043a] PASSED [ 33%]
test_app.py::test_invalid_type[\u043a\u043e\u043b\u043e] PASSED          [ 40%]
test_app.py::test_invalid_type[\u0440\u043e\u043c\u0431] PASSED          [ 46%]
test_app.py::test_invalid_type[] PASSED                                  [ 53%]
test_app.py::test_invalid_type[None] PASSED                              [ 60%]
test_app.py::test_invalid_length[0] PASSED                               [ 66%]
test_app.py::test_invalid_length[-1] PASSED                              [ 73%]
test_app.py::test_invalid_length[5] PASSED                               [ 80%]
test_app.py::test_invalid_length[None] PASSED                            [ 86%]
test_app.py::test_figures_count PASSED                                   [ 93%]
test_app.py::test_figures_content PASSED                                 [100%]

============================== 15 passed in 0.02s ==============================
```

### Запуск тестів із маркером unit

```
============================= test session starts ==============================
platform linux -- Python 3.12.3, pytest-9.2.0, pluggy-1.7.0 -- /usr/bin/python
rootdir: example/testing/02_pytest
configfile: pyproject.toml
plugins: platformdirs-4.13.0
collecting ... collected 15 items / 13 deselected / 2 selected

test_app.py::test_triangle_type PASSED                                   [ 50%]
test_app.py::test_figure_fixture PASSED                                  [100%]

======================= 2 passed, 13 deselected in 0.01s =======================
```

### Навмисно зламаний тест

У `test_figure_fixture` замінили очікувану довжину 10 на 11.

```
============================= test session starts ==============================
platform linux -- Python 3.12.3, pytest-9.2.0, pluggy-1.7.0
rootdir: example/testing/02_pytest
configfile: pyproject.toml
plugins: platformdirs-4.13.0
collected 15 items

test_app.py .F

=================================== FAILURES ===================================
_____________________________ test_figure_fixture ______________________________
test_app.py:14: in test_figure_fixture
    assert figure.get_figure_length == 11
E   assert 10 == 11
E    +  where 10 = <app.Figure object at 0x7fc940a52420>.get_figure_length
=========================== short test summary info ============================
FAILED test_app.py::test_figure_fixture - assert 10 == 11
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
========================= 1 failed, 1 passed in 0.02s ==========================
```

Параметр `-x` зупинив запуск після першої помилки, тому решта тестів не виконувалась. `--tb=short` показав скорочений traceback: рядок з `assert` та різницю між значеннями. Після цього повернули значення 10.

### Різниця між unittest.TestCase та pytest

У `unittest` тести є методами класу, що наслідує `unittest.TestCase`, а перевірки виконують методами на зразок `assertEqual`. Підготовку роблять у `setUp`. У `pytest` достатньо звичайної функції `test_` та `assert`, а дані готують fixtures, які передаються через аргументи. `unittest` входить до стандартної бібліотеки, `pytest` треба встановлювати.

### Приклад параметризації

```python
@pytest.mark.parametrize("figure_type", Figure.FIGURES)
def test_allowed_figure(figure_type):
    assert Figure(figure_type, 1).type == figure_type
```

## Висновок

- **Що зроблено:** написано та запущено тести з `pytest`.
- **Чи досягнуто мети:** так, у кінцевій версії всі тести проходять.
- **Нові знання:** `pytest.raises`, `parametrize`, fixtures, `scope`, маркери, `conftest.py`.
- **Чи вдалося відповісти на всі питання:** так.
- **Чи виконано всі завдання:** так.
- **Складності:** потрібно було розібратися з областю дії fixtures.
- **Feedback:** формат зручний.
- **Suggestions:** додати приклади очікуваних результатів.
