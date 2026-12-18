# Звіт до роботи

**Виконав:** Білокур Роман, група КН41

**Тема:** Загальне тестування та юніт-тести

**Мета роботи:** навчитися перевіряти дані за допомогою `assert` та `raise`, писати юніт-тести з `unittest`, використовувати `subTest` і `mock`.

## Виконання роботи

### Результати виконання завдань

1. Створили перевірку числа `check_number` з `assert`. Для 5 число прийнято, для -1 виведено повідомлення про помилку.
2. Створили функцію `create_name`, яка викликає `ValueError` для порожнього імені.
3. Створили функцію `count_vowels` (українські та англійські голосні) і тести, зокрема для порожнього рядка, цифр та українських літер.
4. Створили клас `Figure`, перевірили властивості `get_figure_type` і `get_figure_length`.
5. Додали метод `get_angles` і тести для квадрата, прямокутника та трикутника (трикутник рівносторонній).
6. Додали тести для нульової, від'ємної довжини та невідомого типу фігури.
7. Використали `setUp`, `tearDown`, `setUpClass`, `tearDownClass`.
8. Додали `subTest` для всіх типів фігур.
9. Створили функцію `input_square` з `input()` і протестували її через `patch`.

Код: [app.py](example/testing/01_general_and_unittest/app.py), [test.py](example/testing/01_general_and_unittest/test.py)

### Команди запуску

```bash
cd example/testing/01_general_and_unittest
python app.py
python test.py
python -m unittest -v
```

### Ручна перевірка (python app.py)

```
квадрат 5 [90, 90, 90, 90]
прямокутник 10 [90, 90, 90, 90]
трикутник 3 [60, 60, 60]
Число 5 правильне
Число -1: Число має бути більшим за нуль!
```

### Результат виконання тестів

```
test_angles_rectangle (test.TestFigure.test_angles_rectangle) ... ok
test_angles_square (test.TestFigure.test_angles_square) ... ok
test_angles_triangle (test.TestFigure.test_angles_triangle) ... ok
test_figure_length (test.TestFigure.test_figure_length) ... ok
test_figure_lengths (test.TestFigure.test_figure_lengths) ... ok
test_figure_type (test.TestFigure.test_figure_type) ... ok
test_negative_length (test.TestFigure.test_negative_length) ... ok
test_unknown_type (test.TestFigure.test_unknown_type) ... ok
test_zero_length (test.TestFigure.test_zero_length) ... ok
test_check_number (test.TestFunctions.test_check_number) ... ok
test_count_symbols (test.TestFunctions.test_count_symbols) ... ok
test_create_name (test.TestFunctions.test_create_name) ... ok
test_divide_by_zero (test.TestFunctions.test_divide_by_zero) ... ok
test_input_square (test.TestFunctions.test_input_square) ... ok
test_vowels_digits (test.TestFunctions.test_vowels_digits) ... ok
test_vowels_empty (test.TestFunctions.test_vowels_empty) ... ok
test_vowels_english (test.TestFunctions.test_vowels_english) ... ok
test_vowels_no_vowels (test.TestFunctions.test_vowels_no_vowels) ... ok
test_vowels_ukrainian (test.TestFunctions.test_vowels_ukrainian) ... ok
test_vowels_uppercase (test.TestFunctions.test_vowels_uppercase) ... ok

----------------------------------------------------------------------
Ran 20 tests in 0.001s

OK
```

### Тест, який спочатку не проходив

У навчальній версії властивість довжини мала помилку: повертала кількість цифр, а не саму довжину.

```python
return len(str(self._length))
```

```
F
======================================================================
FAIL: test_figure_length (test.TestFigure.test_figure_length)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/claude/lab/example/testing/01_general_and_unittest/test.py", line 70, in test_figure_length
    self.assertEqual(5, self.square.get_figure_length)
AssertionError: 5 != 1

----------------------------------------------------------------------
Ran 1 test in 0.000s

FAILED (failures=1)
```

Виправлення:

```python
return self._length
```

```
.
----------------------------------------------------------------------
Ran 1 test in 0.000s

OK
```

### Призначення subTest та mock

`subTest` у тесті `test_figure_lengths` перевіряє всі поєднання трьох типів фігур і трьох довжин. Якщо один набір не пройде, інші все одно перевіряться, а у звіті буде видно тип і довжину, що спричинили помилку.

`patch` у тесті `test_input_square` замінює `input`, тому тест отримує значення "5" без ручного введення. `assert_called_once` перевіряє, що введення запитувалося один раз.

## Висновок

- **Що зроблено:** створено функції та клас `Figure`, написано і запущено юніт-тести.
- **Чи досягнуто мети:** так, усі тести в кінцевій версії проходять.
- **Нові знання:** `assert`, `raise`, `unittest.TestCase`, життєвий цикл тесту, `subTest`, `patch`.
- **Чи вдалося відповісти на всі питання:** так.
- **Чи виконано всі завдання:** так.
- **Складності:** помилка у властивості довжини, яку вдалося знайти за допомогою тесту.
- **Feedback:** формат зручний, бо код, результати та пояснення зібрані в одному місці.
- **Suggestions:** додати приклади очікуваних результатів до завдань.
